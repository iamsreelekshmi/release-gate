import pandas as pd
import random
from datetime import datetime

# Generate sample test data
def generate_sample_data(num_tests=100):
    test_data = []
    priorities = ['low', 'medium', 'high', 'critical']
    statuses = ['pass', 'fail', 'blocked']
    
    for i in range(1, num_tests + 1):
        # Generate realistic test results
        priority = random.choices(priorities, weights=[30, 40, 20, 10])[0]
        
        # Higher priority tests have higher pass rates
        if priority == 'critical':
            status = random.choices(statuses, weights=[85, 10, 5])[0]
        elif priority == 'high':
            status = random.choices(statuses, weights=[88, 8, 4])[0]
        elif priority == 'medium':
            status = random.choices(statuses, weights=[90, 8, 2])[0]
        else:  # low priority
            status = random.choices(statuses, weights=[92, 7, 1])[0]
        
        test_data.append({
            'test_id': f'TEST_{i:04d}',
            'test_name': f'Test Case {i}',
            'status': status,
            'priority': priority,
            'execution_time': random.randint(1, 300),
            'environment': random.choice(['staging', 'production']),
            'module': random.choice(['authentication', 'payment', 'user_mgmt', 'reporting', 'api'])
        })
    
    return pd.DataFrame(test_data)

# Generate and save sample data
if __name__ == "__main__":
    # Generate sample data
    df = generate_sample_data(150)
    
    # Save to Excel in the current workspace
    df.to_excel('sample_test_results.xlsx', index=False)
    print("Sample test results generated: sample_test_results.xlsx")
    
    # Print summary
    print(f"\nSample Data Summary:")
    print(f"Total Tests: {len(df)}")
    print(f"Pass Rate: {(df['status'] == 'pass').mean():.2%}")
    print(f"Status Distribution:")
    print(df['status'].value_counts())
    print(f"\nPriority Distribution:")
    print(df['priority'].value_counts())