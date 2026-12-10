# Return True if seats is within a valid range using Python's chained comparison syntax.
def is_valid_seat_count(seats):
    return 1 <= seats <= 5000
# Chained inequality checks both lower and upper thresholds cleanly in one expression

#Return True if pod_size is non-zero(!=) and seats divide evenly into pod_size (%)
def is_even_pod_fit(seats, pod_size):
    return pod_size != 0 and seats % pod_size == 0

# Route the normalized region string to a hosting cluster using match/case, |, and _.
def get_cluster_route(region):
    # Match cleaned region codes against supported cloud clusters.
    match region:
        # Group North America aliases using |.
        case "us" | "usa" | "na":
            return "us-east-1 (Virginia Primary Cluster)"
        # Group European aliases using |.
        case "eu" | "uk" | "de":
            return "eu-central-1 (Frankfurt GDPR Cluster)"
        # Group India and Asia pacific aliases using |.
        case "in" | "india" | "apac":
            return "ap-south-1 (Mumbai Data Residency Cluster)"
        # Catch-all wildcard fallback for any unlisted region.
        case _:
            return "Manual Compliance Review Required (Unmapped Region)"

# Classify the customer's plan tier using ordered if/elif/else thresholds.
def assign_plan_tier(seats):
    # Checking the highest seat threshold first so fewer comparisons are needed.
    if seats >= 500:
        return "Enterprise Dedicated"
    elif seats >= 100:
        return "Business Scale"
    elif seats >= 10:
        return "Growth Team"
    else:
        return "Starter Solo"

# Orchestrate user inputs, validation, routing and final readiness output.
def main():
    print ("=== Customer Onboarding & API Plan Gatekeeper ===")

    # Cleaning string inputs with .strip and .lower first
    company = input("Customer Company Name: ").strip().title()
    region = input(" Target data region (us, eu, in): ").strip().lower()
    dpa_signed = input("Is security/DPA agreement signed? (yes/no): ").strip().lower()

    # Converting whole-number inputs from str to int for numerica comparisons.
    seats = int(input("Requested user seats (1-5000): "))
    pod_size = int(input("Seats per dedicated worker pod: "))

    # Validate seat count and company name using 'not' and '==' inequality checks.
    if company == "" or not is_valid_seat_count(seats):
        print("\n[Validation Error] Company name cannot be empty and seats must be between 1-5000.")
        return

    # Run helper function and store returned values in local variables.
    plan = assign_plan_tier(seats)
    cluster = get_cluster_route(region)
    even_pods = is_even_pod_fit(seats, pod_size)

    # Use .startwith ("y") so "y", "yes", or "yep" all count as signed.
    ready_to_provision = dpa_signed.startswith("y") and region != ""

    # Print a clear onboarding summary in the terminal.
    print("\n --- Onboarding Gatekeeper Summary ---")
    print(f"Customer: {company}")
    print(f" Assigned Plan: {plan}")
    print(f"Target Cluster: {cluster}")
    print(f"Ready to Provision: {ready_to_provision}")

    # Checking pod capacity parity using modulo (%) and branch cleanly.
    if pod_size == 0:
        print("Pod Allocation: Invalid (pod_size cannot be 0).")
    elif even_pods:
        print(f"Pod Allocation: Balanced ({seats} seats fit evenly into pods of {pod_size}).")
    else:
        remainder = seats % pod_size
        print(f"Pod Allocation: Unbalanced ({remainder} extra seats beyond full pods of {pod_size}).")

main()