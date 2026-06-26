import requests
import re
import sys
import json




def save_mr_diffs(project_id, private_token, merge_request_id):
    url = f"http://10.240.244.14/api/v4/projects/{project_id}/merge_requests/{merge_request_id}/changes"
    headers = {
        'PRIVATE-TOKEN': private_token
    }

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        change_file = response.json()
        with open('filelist.txt', 'w') as file:
            for changes in change_file['changes']:
                file.write(f"{changes['new_path']}\n")
    else:
        print(f"Failed to retrieve diffs: {response.status_code}")
        print(response.text)


def process_file():
    with open('filelist.txt', 'r', encoding= 'utf-8') as file:
        lines = file.readlines()

    cleaned_lines = [re.sub(r'/.*', '', line).strip() for line in lines]
    sorted_lines = sorted(cleaned_lines)
    unique_lines = list(dict.fromkeys(sorted_lines))  

    with open('patchfiles.txt', 'w') as file:
        for line in unique_lines:
            file.write(line + '\n')



def main():
    project_id = '328'
    private_token = 'glpat- '  



    merge_request_id = 8779
    if merge_request_id:

        save_mr_diffs(project_id, private_token, merge_request_id)

        process_file()

if __name__ == "__main__":
    main()