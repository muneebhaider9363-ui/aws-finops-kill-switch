# AWS-FinOps-Kill-Switch 🌩️🛑

> **Automated Cloud Infrastructure Auditing & Termination Protocol**

<div align="center">

[![Python](https://img.shields.io/badge/Language-Python_3-blue.svg)](https://www.python.org/)
[![Boto3](https://img.shields.io/badge/SDK-Boto3-yellow.svg)](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
[![AWS](https://img.shields.io/badge/Platform-AWS_Cloud-orange.svg)](https://aws.amazon.com/)
[![LocalStack](https://img.shields.io/badge/Testing-LocalStack-green.svg)](https://localstack.cloud/)
[![Docker](https://img.shields.io/badge/Engine-Docker-blue.svg)](https://www.docker.com/)
[![FinOps](https://img.shields.io/badge/Type-FinOps_Automation-darkred.svg)](#)

*A sophisticated proof-of-concept demonstrating serverless FinOps automation, API interaction, and zero-budget cloud engineering.*

</div>

---

## 🎯 Project Overview

This project demonstrates the creation of an automated **"Kill Switch"** implemented entirely in **Python 3** using the **Boto3 SDK**. Operating at the cloud management level, the script interfaces directly with the AWS EC2 API to identify and terminate rogue or forgotten instances, showcasing advanced DevSecOps automation, environment isolation, and financial operations (FinOps) logic.

### 🔥 Key Highlights

- **🌩️ Cloud API Integration** - Direct programmatic manipulation of AWS infrastructure via Boto3
- **🛡️ Environment Isolation** - Built and tested safely using Docker and LocalStack sandboxes
- **🐍 JSON Payload Parsing** - Dynamic extraction of instance IDs from complex, multi-layered API responses
- **⚙️ Idempotent Execution** - Safe to run continuously without breaking existing architecture or crashing
- **💻 Terminal-Native Deployment** - Full Git version control and CLI-based authentication via `gh`
- **💰 Cost Optimization** - Directly addresses the enterprise problem of orphaned compute waste

---

## 🏗️ Technical Architecture

### System Design Overview

```text
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  Local Terminal │    │  Python Engine  │    │ LocalStack (AWS)│
│  (.venv Active) │───▶│  kill_switch.py │───▶│  Docker Engine  │
│  Trigger Script │    │  (Boto3 Client) │    │  Port 4566      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │                        │
                              ▼                        ▼
                    ┌─────────────────┐    ┌─────────────────┐
                    │  JSON Parsing   │    │  EC2 API        │
                    │  Find 'running' │◀───│  Describe/Kill  │
                    └─────────────────┘    └─────────────────┘
```

### Infrastructure State Table

| Target State | JSON Value | Action Taken | Purpose |
|--------------|------------|--------------|---------|
| **Active** | `running` | `terminate_instances` | Stop immediate billing leaks and secure budget |
| **Offline** | `stopped` | `pass` | Ignore dormant assets intentionally powered down |
| **Dead** | `terminated` | `pass` | Maintain historical logs without throwing errors |

---

## 💻 Technology Stack

### Core Development Tools

- **🐍 [Python 3](https://www.python.org/)** - Core automation logic and execution engine
- **📦 [Boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)** - Official AWS SDK for Python API communication
- **☁️ [LocalStack](https://localstack.cloud/)** - Offline AWS cloud emulator for zero-budget, risk-free testing
- **🐳 [Docker](https://www.docker.com/)** - Containerized environment engine hosting the local cloud
- **🐙 [GitHub CLI (gh)](https://cli.github.com/)** - Remote repository management and terminal-native deployment

### Programming Environment

```python
ec2 = boto3.client(
    'ec2',
    endpoint_url='http://localhost:4566', 
    region_name='us-east-1',
    aws_access_key_id='test',
    aws_secret_access_key='test'
)
```

- **Endpoint Override** - Intercepts API calls to route locally instead of the public internet
- **Stateless Execution** - Script requires no external database; relies entirely on real-time API state

---

## 🚀 Implementation Details

### Core Logic: Target Acquisition

**Core Responsibilities:**
- **State Enumeration** - Ingest massive JSON payloads detailing current infrastructure state
- **Conditional Filtering** - Isolate instances currently bleeding resources (`running` state)
- **Data Extraction** - Pull the unique `InstanceId` required for the termination payload

```python
# Extracting active targets from the AWS JSON response
for reservation in response['Reservations']:
    for instance in reservation['Instances']:
        if instance['State']['Name'] == 'running':
            instance_id = instance['InstanceId']
            rogue_instances.append(instance_id)
            print(f"Target Acquired: Server {instance_id} is RUNNING.")
```

### Core Logic: Execution Protocol

**Advanced Features:**
- **Batch Processing** - Passes an array of IDs to terminate multiple servers in a single API call
- **Graceful Exits** - Handles empty arrays without crashing if no servers are found

```python
# Firing the termination protocol
if rogue_instances:
    print(f"Executing termination protocol on {len(rogue_instances)} server(s)...")
    ec2.terminate_instances(InstanceIds=rogue_instances)
    print("Success: All rogue servers terminated. Budget secured.")
else:
    print("Scan complete. No running servers found.")
```

---

## 🛠️ Development Workflow

### Phase 1: Environment Preparation

**Prerequisites Setup:**
```bash
# Isolate the environment to prevent system conflicts
python3 -m venv .venv
source .venv/bin/activate

# Install core SDKs and AWS CLI wrappers
pip install boto3 awscli-local localstack

# Boot the offline cloud engine
localstack start -d
```

### Phase 2: Provisioning the Target (Red Team)

```bash
# Spin up a rogue EC2 instance to simulate cloud waste
awslocal ec2 run-instances \
    --image-id ami-12345678 \
    --count 1 \
    --instance-type t2.micro
```

### Phase 3: Execution & Verification (Blue Team)

```bash
# Run the automated FinOps kill switch
python3 kill_switch.py

# Verify the server state has changed from 'running' to 'terminated'
awslocal ec2 describe-instances
```

---

## 🎓 Educational Objectives

### Learning Outcomes

- **🔌 API Mastery** - Interacting with enterprise cloud endpoints via standardized SDKs
- **💰 Cost Engineering** - Understanding the financial impact of orphaned infrastructure (FinOps)
- **📦 Environment Sandboxing** - Utilizing Python virtual environments and Docker containers to protect local host systems
- **📜 JSON Navigation** - Parsing complex, nested dictionary structures dynamically
- **⚙️ Bash/Linux Proficiency** - Managing permissions, user groups, and background services

### DevSecOps Insights

- **IAM Least Privilege** - The importance of restricting script execution to specific, scoped roles
- **Automation Reliability** - Building idempotent scripts that fail safely
- **Shift-Left Testing** - Proving cloud architecture locally before deploying to live AWS accounts

---

## ⚠️ Security & Ethics

### Development Use Only

This project was developed **strictly for educational purposes** in DevSecOps research. Key considerations:

- **🔒 Controlled Environment** - The script is currently hardcoded to interface with offline `localhost` endpoints.
- **🚫 Production Warning** - Do not deploy this script to a live AWS production environment without modifying the IAM policies to ensure it does not terminate mission-critical infrastructure.
- **📚 Academic Purpose** - Designed to simulate automated FinOps auditing.

---

## 🏆 Project Achievements

### Technical Accomplishments

- ✅ **Complete API Integration** - Successful read/write access to AWS services
- ✅ **Offline Emulation** - Bypassed cloud billing requirements utilizing LocalStack
- ✅ **Terminal Native** - Entire pipeline executed via Linux command line
- ✅ **Version Controlled** - Secure Git deployment with `.gitignore` credential protection

---

## 🚀 Future Enhancements

### Potential Improvements

- **☁️ Serverless Deployment** - Porting the script to an **AWS Lambda** function
- **⏱️ EventBridge Automation** - Setting up a cron schedule for nightly automated scans
- **🔔 ChatOps Integration** - Adding Discord/Slack webhooks to send alerts when a server is killed
- **🌍 Multi-Region Scanning** - Expanding the script to loop through all AWS regions simultaneously

---

## 📚 Resources & References

### Technical Documentation
- **[Boto3 EC2 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/ec2.html)** - Official API reference for Python
- **[LocalStack Documentation](https://docs.localstack.cloud/getting-started/)** - Emulator setup and configuration
- **[AWS FinOps Guide](https://aws.amazon.com/financial-services/finops/)** - Best practices for cloud financial management

---

## 📄 License & Disclaimer

This project is released under an **Open Source Educational License** with the following terms:

- **No Warranty** - Provided as-is for learning purposes
- **User Responsibility** - Users are fully responsible for any cloud charges incurred if they modify the script to point at live AWS accounts.

---

<div align="center">

**🎓 Developed for Software Engineering & DevSecOps Portfolio**

*Advancing cloud infrastructure education through hands-on technical automation*

[![University](https://img.shields.io/badge/Institution-Wah_Engineering_College-blue.svg)](#)
[![Degree](https://img.shields.io/badge/Degree-Software_Engineering-purple.svg)](#)
[![Focus](https://img.shields.io/badge/Focus-Cloud_Security-teal.svg)](#)
[![Project](https://img.shields.io/badge/Type-Automation_Project-orange.svg)](#)

---

**"Build the tools that secure the infrastructure."** 

**⭐ Star this repository if it helped your DevSecOps learning journey!**

</div>
