#!/usr/bin/python

from ansible.module_utils.basic import AnsibleModule
import json
import pandas as pd
import matplotlib.pyplot as plt

def run_module():
    module_args = dict(
        input_file=dict(type='str', required=True),
        output_chart=dict(type='str', required=False, default="reports/features_summary.png")
    )

    result = dict(
        changed=False,
        msg="",
        chart_path=""
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    input_file = module.params['input_file']
    output_chart = module.params['output_chart']

    try:
        # Load JSON
        with open(input_file) as f:
            data = json.load(f)

        # Normalize into DataFrame
        df = pd.json_normalize(data, sep='_')
        feature_cols = [c for c in df.columns if c.startswith("features_")]

        # Count enabled features
        summary = df[feature_cols].sum().sort_values(ascending=False)

        # Plot bar chart
        plt.figure(figsize=(12,6))
        summary.plot(kind='bar', color='steelblue')
        plt.title("Feature Enablement Across Devices")
        plt.xlabel("Feature")
        plt.ylabel("Number of Devices Enabled")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig(output_chart)

        result['changed'] = True
        result['msg'] = "Feature analysis completed"
        result['chart_path'] = output_chart

    except Exception as e:
        module.fail_json(msg=str(e), **result)

    module.exit_json(**result)

def main():
    run_module()

if __name__ == '__main__':
    main()
