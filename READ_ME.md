## 🚀 AWS Bedrock AgentCore Tutorial: Deploy Your First FinTech Agent Step-By-Step! 


![Tutorial Thumbnail](https://github.com/Spidy20/Sagemaker-Tutorials/blob/master/Tutorial%20-%204%20Serverless%20SKlearn%20Inference/yt_thumbnail.jpg)

[Watch the Tutorial here ►](https://youtu.be/vqQxtVqEtRw)

[AWS Official Blog](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-get-started-toolkit.html)

### Overview
-----------------

This tutorial walks you through building an agent using AWS Bedrock AgentCore. We’ll create a simple banking assistant that identifies IFSC codes and returns relevant bank information.

### Tutorial Content
-----------------

In this tutorial, we cover the following steps:

**Step 1:** Launch an EC2 instance or use your local machine

**Step 2:** Set up the environment and install all dependencies

**Step 3:** Develop the tool logic and Agent Runtime application

**Step 4:** Test the Agent Runtime locally

**Step 5:** Deploy the AgentCore runtime

**Step 6:**: Configure monitoring and logging for AgentCore

**Step 7:** Test the agent through the Streamlit app

**Step 8:** Clean up and delete the resources

**Step 9:** Conclusion and final notes

### AWS Services Used
-----------------
- **AWS Bedrock Agentcore**              : Python 3.11 serverless runtime
- **AWS Bedrock Models**  : To deploy agent runtime
- **AWS ECR**                    : To store Docker Images of the Agent App


### File Structure
-----------------
```text
ML-Inferenc-App/
├─ agent.py # Agent App
├─ app.py # Test Streamlit App
├─ requirements.txt # Python Depedencies

```

### Commands
-----------------
#### Run Agent Locally
```shell
python3 agent.py
```

#### Test Agent with CURL
```shell
curl -X POST http://localhost:8080/invocations \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Hello tell me about UCBA0000184!"}'
```

#### Configure Agent in AWS Agentcore
```shell
agentcore configure -e agent.py -r ap-south-1
```

#### Deploy Agent in AWS Agentcore
```shell
agentcore launch
```

### Support
-----------------

If you find this tutorial helpful, please consider giving it a star⭐ or forking the repository to support our work.

- [Buy me a Coffee☕](https://www.buymeacoffee.com/spidy20)
- [Donate via PayPal (Your support inspires us to create more projects)](https://www.paypal.me/spidy1820)
- Donate me via UPI🇮🇳  - kushalbhavsar1@ybl
