import sys

# Simulate command-line arguments (instead of user input)
# First element is always the script name, so we mimic that
sys.argv = ["scores.py", "65", "70", "45", "80", "55"]

# Check if scores are provided
if len(sys.argv) < 2:
    print("Usage: python scores.py <score1> <score2> ...")
else:
    # Convert arguments to numbers
    scores = [float(x) for x in sys.argv[1:]]
    
    # Calculate average
    average = sum(scores) / len(scores)
    
    # Display results
    print("Scores:", scores)
    print("Average:", average)
    
    # Simple pass/fail check
    if average >= 50:
        print("Result: Pass")
    else:
        print("Result: Fail")