# DevOps Project - GraphQL Todo API

A complete DevOps project demonstrating containerization, infrastructure as code, and CI/CD pipelines. This project deploys a GraphQL Todo API on AWS EC2 using Docker, with infrastructure managed by Terraform and automated deployments via GitHub Actions.

## Tech Stack

- **API**: Python + FastAPI + Strawberry GraphQL
- **Database**: PostgreSQL
- **Container**: Docker
- **Infrastructure**: Terraform + AWS EC2
- **CI/CD**: GitHub Actions

## Project Structure

```
DevOps-project/
├── app/                    # Python application
│   ├── __init__.py
│   ├── main.py            # FastAPI application
│   ├── models.py          # SQLAlchemy models
│   ├── schema.py          # GraphQL schema
│   └── database.py        # Database connection
├── terraform/              # Infrastructure as Code
│   ├── main.tf            # AWS resources
│   ├── variables.tf       # Configuration variables
│   ├── outputs.tf         # Output values
│   └── terraform.tfvars.example
├── .github/workflows/      # CI/CD pipelines
│   ├── ci.yml             # Build and test
│   └── deploy.yml         # Deploy to EC2
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Quick Start - Local Development

### Prerequisites
- Python 3.11+
- Docker & Docker Compose

### Option 1: Run with Docker (Recommended)

```bash
# Start PostgreSQL and API
docker-compose up --build
```

This starts:
- PostgreSQL on port `5432`
- GraphQL API on port `8000`

Access the GraphQL Playground at: http://localhost:8000/graphql

### Option 2: Run with Python (requires local PostgreSQL)

```bash
# Start PostgreSQL first (via Docker)
docker-compose up db -d

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
uvicorn app.main:app --reload
```

## Connect with DBeaver

You can use DBeaver to manage the PostgreSQL database.

### Connection Settings

| Setting | Value |
|---------|-------|
| Host | `localhost` |
| Port | `5432` |
| Database | `tododb` |
| Username | `postgres` |
| Password | `postgres` |

### Steps

1. Open DBeaver
2. Click "New Database Connection" (or `Ctrl+Shift+N`)
3. Select "PostgreSQL"
4. Enter the connection settings above
5. Click "Test Connection" to verify
6. Click "Finish"

You can now browse the `todos` table and run SQL queries directly.

## GraphQL API Usage

### Query All Todos
```graphql
query {
  todos {
    id
    title
    description
    completed
    createdAt
  }
}
```

### Create a Todo
```graphql
mutation {
  createTodo(input: {
    title: "Learn DevOps"
    description: "Complete the DevOps project"
  }) {
    id
    title
    completed
  }
}
```

### Update a Todo
```graphql
mutation {
  updateTodo(id: 1, input: {
    completed: true
  }) {
    id
    title
    completed
  }
}
```

### Delete a Todo
```graphql
mutation {
  deleteTodo(id: 1)
}
```

## AWS Deployment

### Step 1: AWS CLI Setup

1. **Create an AWS Account** (if you don't have one):
   - Go to https://aws.amazon.com
   - Click "Create an AWS Account"
   - Follow the registration process

2. **Create an IAM User**:
   - Go to AWS Console > IAM > Users
   - Click "Create user"
   - Username: `devops-terraform`
   - Select "Programmatic access"
   - Attach policy: `AdministratorAccess` (or create a custom policy)
   - Save the Access Key ID and Secret Access Key

3. **Install AWS CLI**:
   ```bash
   # macOS
   brew install awscli

   # Linux
   curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
   unzip awscliv2.zip
   sudo ./aws/install

   # Windows
   # Download from https://aws.amazon.com/cli/
   ```

4. **Configure AWS CLI**:
   ```bash
   aws configure
   # Enter your Access Key ID
   # Enter your Secret Access Key
   # Default region: us-east-1
   # Default output format: json
   ```

5. **Verify Configuration**:
   ```bash
   aws sts get-caller-identity
   ```

### Step 2: Create SSH Key Pair

```bash
# Create key pair in AWS
aws ec2 create-key-pair --key-name graphql-todo-key --query 'KeyMaterial' --output text > graphql-todo-key.pem
chmod 400 graphql-todo-key.pem
```

### Step 3: Deploy with Terraform

```bash
cd terraform

# Create terraform.tfvars from example
cp terraform.tfvars.example terraform.tfvars

# Edit terraform.tfvars with your values
# key_name = "graphql-todo-key"

# Initialize Terraform
terraform init

# Preview changes
terraform plan

# Apply changes
terraform apply
```

After successful deployment, Terraform will output:
- Public IP address
- SSH command
- GraphQL endpoint URL

### Step 4: Configure GitHub Secrets

Go to your GitHub repo > Settings > Secrets and variables > Actions

Add the following secrets:

| Secret Name | Description |
|------------|-------------|
| `EC2_HOST` | Public IP from Terraform output |
| `EC2_SSH_KEY` | Contents of your .pem file |
| `GHCR_TOKEN` | GitHub Personal Access Token with `read:packages` scope |
| `DB_PASSWORD` | PostgreSQL password (use a strong password in production) |

### Step 5: Deploy

Push to the `main` branch to trigger the CI/CD pipeline:

```bash
git add .
git commit -m "Initial deployment"
git push origin main
```

## Infrastructure Cleanup

To avoid AWS charges, destroy the infrastructure when not in use:

```bash
cd terraform
terraform destroy
```

## CI/CD Pipeline

### Continuous Integration (ci.yml)
- Triggers on push/PR to main branch
- Runs Python linting with Ruff
- Builds Docker image
- Pushes to GitHub Container Registry

### Continuous Deployment (deploy.yml)
- Triggers after successful CI
- SSHs into EC2 instance
- Pulls latest Docker image
- Restarts container with zero downtime

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /` | API information |
| `GET /health` | Health check |
| `GET /graphql` | GraphQL Playground |
| `POST /graphql` | GraphQL API |

## License

MIT
