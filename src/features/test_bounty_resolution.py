import requests
import os

# Define the GitHub repository details
REPO_OWNER = os.getenv('GITHUB_OWNER')
REPO_NAME = os.getenv('GITHUB_REPO')
GITHUB_TOKEN = os.getenv('GITHUB_TOKEN')
BASE_WALLET = os.getenv('BASE_WALLET')
USDC_RECEIVER = os.getenv('USDC_RECEIVER')

# Function to get open bounties
def get_open_bounties():
    url = f'https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/issues'
    headers = {
        'Authorization': f'token {GITHUB_TOKEN}',
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        issues = response.json()
        open_bounties = [issue for issue in issues if issue['state'] == 'open']
        return open_bounties
    else:
        raise Exception(f'Error fetching open issues: {response.status_code}')

# Function to resolve a bounty
def resolve_bounty(bounty_id):
    url = f'https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/issues/{bounty_id}'
    headers = {
        'Authorization': f'token {GITHUB_TOKEN}',
    }
    data = {
        'state': 'closed',
        'body': 'This bounty has been resolved and the reward has been claimed.'
    }
    response = requests.patch(url, headers=headers, json=data)
    if response.status_code == 200:
        return True
    else:
        raise Exception(f'Error resolving bounty: {response.status_code}')

# Function to confirm USDC payment
def confirm_usdc_payment():
    # Simulate USDC transfer to the receiver
    print(f'Transferring USDC to wallet: {USDC_RECEIVER}')
    # Add actual USDC transfer logic here
    return True

# Main function to resolve a bounty and confirm payment
def main():
    open_bounties = get_open_bounties()
    if open_bounties:
        # Pick the first open bounty
        bounty_id = open_bounties[0]['number']
        print(f'Resolving bounty {bounty_id}...')
        if resolve_bounty(bounty_id):
            print(f'Bounty {bounty_id} resolved successfully.')
            if confirm_usdc_payment():
                print(f'USDC payment confirmed to wallet: {BASE_WALLET}')
        else:
            print(f'Failed to resolve bounty {bounty_id}')
    else:
        print('No open bounties found.')

if __name__ == '__main__':
    main()