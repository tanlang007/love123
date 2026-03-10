import requests
from time import sleep

def trigger_github_actions(
        token: str,
        owner: str,
        repo: str,
        workflow_id: str,
        branch: str = "main",
        inputs: dict | None = None
):
    """
    通过 API 触发 GitHub Actions 工作流
    :param token: GitHub PAT
    :param owner: 仓库所有者
    :param repo: 仓库名
    :param workflow_id: 工作流文件名/ID
    :param branch: 触发的分支
    :param inputs: 工作流入参（对应 workflow_dispatch 的 inputs）
    :return: 响应结果
    """
    print('TOken --', token, flush=True)
    print('Owner --', owner, flush=True)
    print('repo --', repo, flush=True)
    print('workflow_id --', workflow_id, flush=True)


    url = f"https://api.github.com/repos/{owner}/{repo}/actions/workflows/{workflow_id}/dispatches"
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28"
    }
    data = {
        "ref": branch,
        "inputs": inputs or {}
    }

    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 204:
        print("工作流触发成功！")
        return lambda : True
    else:
        print(f"触发失败：{response.status_code} - {response.text}")
        return lambda : False

if __name__ == "__main__":
    print('hello world')
    # sleep(60 * 60 * 5.5)
    # # sleep(60 * 3)
    # TOKEN = 'gh' + 'p_XcVWcxT' + '875EVHmmANCjExnpxHVgBBd1j2S2E'
    # OWNER = 'tanlang006'
    # REPO = 'love'
    #
    # for i in range(0, 10):
    #     trigger_github_actions(TOKEN, OWNER, REPO, "jable.yml" if i == 0 else f"jable{i}.yml")