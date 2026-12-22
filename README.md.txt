# DevSecOps CI/CD Pipeline on AWS (`devsecops-cicd-aws`)

Automated DevSecOps CI/CD pipeline for a containerized Python Flask API using **GitHub Actions**, **pytest**, **pip-audit**, **SonarCloud**, **Docker**, **Trivy**, **Amazon ECR**, and **Amazon EC2**.

## Architecture

```text
Git Push (main)
  └── GitHub Actions
        ├── test-and-security: pytest + coverage, pip-audit, SonarCloud scan
        └── build-scan-push-deploy:
              ├── Docker build (SHA + latest tags)
              ├── Trivy image scan (CRITICAL, exit-code: 1)
              ├── Push to Amazon ECR (ap-south-1)
              └── SSH deploy -> EC2 (deploy/deploy.sh) -> Gunicorn (port 5000)