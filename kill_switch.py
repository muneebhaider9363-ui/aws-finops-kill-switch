import boto3

# 1. Build the bridge to our LocalStack Sandbox
# In the real world, you remove the 'endpoint_url' line, and it talks to real AWS.
ec2 = boto3.client(
    'ec2',
    endpoint_url='http://localhost:4566', 
    region_name='us-east-1',
    aws_access_key_id='test',
    aws_secret_access_key='test'
)

def hunt_and_terminate():
    print("Initiating cloud scan...")
    
    # This single line replaces the 'describe-instances' command you just ran
    response = ec2.describe_instances()
    
    rogue_instances = []

    # 2. Navigate the JSON Wall
    # AWS groups servers into "Reservations". We loop through them.
    for reservation in response['Reservations']:
        for instance in reservation['Instances']:
            # Check if the server is actually turned on
            if instance['State']['Name'] == 'running':
                instance_id = instance['InstanceId']
                rogue_instances.append(instance_id)
                print(f"Target Acquired: Server {instance_id} is currently RUNNING.")

    # 3. The Execution
    if rogue_instances:
        print(f"Executing termination protocol on {len(rogue_instances)} server(s)...")
        # This sends the kill command to AWS
        ec2.terminate_instances(InstanceIds=rogue_instances)
        print("Success: All rogue servers terminated. Budget secured.")
    else:
        print("Scan complete. No running servers found.")

if __name__ == "__main__":
    hunt_and_terminate()
