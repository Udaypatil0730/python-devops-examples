ec2_instances = ["i-0abc123", "i-0def456", "i-0ghi789"]
ec2_instances.append("i-0jkl012")   # Add new instance
ec2_instances.remove("i-0def456")   # Remove terminated instance

print("EC2 Instances:", ec2_instances)

# 2. Tuple → Fixed, immutable (AWS Config - should not change)
aws_config = ("us-east-1", "123456789012")
print("AWS Config (Region, Account):", aws_config)

# 3. Dictionary → Key-Value store (metadata of an instance)
ec2_metadata = {
    "id": "i-0abc123",
    "type": "t2.micro",
    "region": aws_config[0],
    "state": "running"
}
ec2_metadata["state"] = "stopped"   # Update state

print("EC2 Metadata:", ec2_metadata)

# 4. Set → Unique, unordered (security group allowed ports)
allowed_ports = {22, 80, 443, 443}  # duplicates auto-removed
allowed_ports.add(8080)             # add new port
allowed_ports.discard(22)           # remove SSH for security

print("Allowed Ports:", allowed_ports)
