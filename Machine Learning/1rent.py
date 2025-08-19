import dns.resolver
import time

def resolve_hostname(hostname, retries=3, timeout=2):
    """
    Resolve a hostname to its IP address with a retry mechanism.

    Parameters:
    - hostname (str): The domain name to resolve.
    - retries (int): The number of retry attempts if resolution fails.
    - timeout (int): The timeout duration in seconds for each query.

    Returns:
    - str: The resolved IP address or an error message if resolution fails.
    """
    resolver = dns.resolver.Resolver()
    resolver.timeout = timeout
    resolver.lifetime = timeout

    for attempt in range(1, retries + 1):
        try:
            print(f"Attempt {attempt}: Resolving {hostname}...")
            answer = resolver.resolve(hostname)
            ip_address = answer[0].to_text()
            print(f"Resolved {hostname} to {ip_address}")
            return ip_address
        except dns.exception.Timeout:
            print(f"Attempt {attempt}: Query timed out. Retrying...")
        except dns.resolver.NXDOMAIN:
            return f"Error: The domain {hostname} does not exist."
        except dns.resolver.NoAnswer:
            return f"Error: No answer was received for {hostname}."
        except dns.resolver.NoNameservers:
            return f"Error: No nameservers available to resolve {hostname}."
        time.sleep(1)  # Wait for a moment before retrying

    return f"Error: Failed to resolve {hostname} after {retries} attempts."

# Example usage
if __name__ == "__main__":
    hostname_to_resolve = "google.com"  # Replace with the domain you want to resolve
    retries = 3  # Configurable retries
    timeout = 2  # Configurable timeout in seconds

    result = resolve_hostname(hostname_to_resolve, retries, timeout)
    print(result)
