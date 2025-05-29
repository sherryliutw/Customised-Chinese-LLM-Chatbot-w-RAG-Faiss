import json
import csv
import sys

def main():
    input_json = 'questions_with_correct_and_generated_answers_db.json'
    output_csv = 'QA_database_rows.csv'

    with open(input_json, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Extract the list under the 'validation' key
    qa_list = data.get('validation', [])
    if not qa_list:
        print('No data found under "validation" key.')
        return

    # Determine columns from the first item
    first_item = qa_list[0]
    columns = list(first_item.keys())

    with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=columns)
        writer.writeheader()
        for qa in qa_list:
            writer.writerow(qa)
    print(f'Wrote {len(qa_list)} rows to {output_csv}')

if __name__ == '__main__':
    main()
