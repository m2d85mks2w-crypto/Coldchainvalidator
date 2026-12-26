def generate_report(is_valid, messages, df):
    if is_valid:
        status = "PASS"
    else:
        status = "FAIL"
    
    report = f"""
Cold Chain Validation Report

Status: {status}
Total Rows: {len(df)}
Average Temp: {df['temp_c'].mean():.2f} C
Min Temp: {df['temp_c'].min()} C
Max Temp: {df['temp_c'].max()} C

Details:
"""
    for msg in messages:
        report += f"- {msg}\n"
    
    return report