# DAY3 EFS → S3 예약 동기화 · CloudFront · 데이터 복구

[화면 공개용 발췌](../verification/1130-observed-results.log) · [DAY2 이관 결과](1127-source-and-target-evidence.md)

## 신규 파일 예약 동기화
10:32 KST 업로드된 사용자 화면: notice namespace의 smoke-s3-sync CronJob(매분, Asia/Seoul)을 시험 중 suspend=false로 변경. 실제 Green Pod의 공유 첨부 경로에서 유일한 시험 파일 생성 후 SHA-256 계산, `aws s3api list-objects-v2`로 5초 간격 대상 키 조회. 생성 전 측정 시작부터 발견까지 24초, S3 재다운로드 SHA 일치. 예약 Job 두 개 Complete 1/1(각 14초). 검증 후 `kubectl patch cronjob smoke-s3-sync -n notice -p '{"spec":{"suspend":true}}'`와 get cronjob으로 True/Active 0 확인. 24초는 한 표본의 관측 지연이며 SLA/RPO 보장이 아니다. 현재 지속 자동 동기화 운영 여부는 최신 재조회 필요.
## CloudFront/OAC
11:01 KST 화면: 배포 Enabled true, 조회 당시 InProgress. S3 REST origin에 OAC sigv4/always, bucket policy는 CloudFront principal의 s3:GetObject와 특정 distribution SourceArn으로 제한. 실제 객체 직접 HTTPS 403, CloudFront HTTPS 200 및 기존 첨부 189,525 bytes/동일 SHA-256. 동일 URL 3회 HTTP/2 200, Miss→Hit→Hit, age 2·4. ALB 앱 HTTPS와 별개. `FILE_BASE_URL`은 팀원에게 비공개 값으로 인계한다. 배포 ID·도메인·bucket/key는 변수로만 표기.
조회 명령(사용자 화면 기반): `aws cloudfront get-distribution --id "$CF_ID"`; `aws cloudfront get-origin-access-control --id "$OAC_ID"`; `aws s3api get-bucket-policy --bucket "$BUCKET"`; `curl -sS -o /dev/null -w '%{http_code}' "https://${BUCKET}.s3.ap-northeast-2.amazonaws.com/${S3_KEY}"`; `curl -fsS --max-time 30 "https://${CF_DOMAIN}/${S3_KEY}" -o "$DOWNLOAD"`; `wc -c "$DOWNLOAD"`; `sha256sum "$DOWNLOAD"`. 실제 주소를 출력하는 원본은 공개하지 않는다.
## RDS 시점 복원(PITR)
운영 MariaDB 10.11.19, db.t3.micro, 20GiB gp3, private, 암호화, Single-AZ, 보존 1일, 삭제 보호 true. 자동 백업 active, 3개 available 스냅샷. 콘솔에서 사용자 지정 12:24 KST 복원 시점으로 별도 시험 DB 생성. 12:42:28 KST 측정 시작, waiter 12:55:03 완료: 12분35초(측정 시작~available, 애플리케이션 전체 RTO 아님).
실제 `aws rds describe-db-instances`, `aws rds describe-db-instance-automated-backups`, `aws rds wait db-instance-available --db-instance-identifier "$RESTORE_DB" --region ap-northeast-2`. 처음 관리 EC2에서 앱 계정 인증 ERROR 1045; 앱 계정은 두 앱 서브넷으로 Host 제한, 관리 계정으로 서버 인증서 검증 연결 성공. `mariadb -h "$RESTORE_HOST" -P 3306 -u "$MASTER_USER" --ssl-ca="$CA_FILE" --ssl-verify-server-cert -p boarddb`; `SHOW SESSION STATUS LIKE 'Ssl_cipher';`, `SHOW FULL TABLES;`, `SELECT * FROM v_migration_check;`. TLS_AES_256_GCM_SHA384, 15/2/6 및 두 비교 화면 digest 일치, 기존 첨부 189525 bytes와 SHA 일치. 11/27 이관 14/1/6과 다르며 신규 업무 시험 이후 데이터이므로 오차로 단정하지 않는다. DB 삭제 요청 후 14:02 후속 CLI에서 운영 DB만 available, 시험 SG ENI 없음. SG 자체 삭제는 별도 확인. 복원 후 실제 사용자 서비스 전환 및 측정된 데이터 손실 시간은 미검증.
## S3 Versioning 복구
별도 restore-tests/day3 시험 키에 23-byte 텍스트 AES256 저장. version ID 확인 → 일반 delete-object로 marker 생성 → head-object 404 → 시험 키/marker ID 확인 후 marker만 삭제 → 다운로드 후 sha256sum/cmp 일치, S3 RECOVERY PASS. 이후 시험 객체 version 삭제 및 해당 prefix Versions/DeleteMarkers 없음 확인. 실제 운영 첨부를 삭제한 것이 아니다. 재실행 시 반드시 시험 키만 사용, 실제 식별자 비공개.
