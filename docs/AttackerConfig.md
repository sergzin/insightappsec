# AttackerConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**parameters_to_attack_before_limiting_attacks** | **int** |  | [optional] 
**links_to_attack_before_limiting_attacks** | **int** |  | [optional] 
**max_same_name_parameter_attack_points** | **int** |  | [optional] 
**max_same_cookie_parameter_attack_points** | **int** |  | [optional] 
**max_same_name_parameter_attack_points_per_link** | **int** |  | [optional] 
**max_parameter_attack_points_per_link** | **int** |  | [optional] 
**max_normalized_same_name_parameter_attack_points_per_link** | **int** |  | [optional] 
**apply_crawler_constraints** | **bool** |  | [optional] 
**max_number_of_scheduled_passive_attacks** | **int** |  | [optional] 
**min_cookie_lifetime_for_attacks** | **int** |  | [optional] 
**max404_findings_per_module** | **int** |  | [optional] 
**exclude_low_confidence_findings** | **bool** |  | [optional] 
**out_of_band_host** | **str** |  | [optional] 
**max_severity_for_traffic_reduction** | **str** |  | [optional] 
**min_response_size_for_traffic_reduction** | **int** |  | [optional] 
**scope_constraint_list** | [**List[ScopeConstraint]**](ScopeConstraint.md) |  | [optional] 
**default_do_not_attack_param_list** | [**List[DefaultDoNotAttackParam]**](DefaultDoNotAttackParam.md) |  | [optional] 
**user_do_not_attack_param_list** | [**List[UserDoNotAttackParam]**](UserDoNotAttackParam.md) |  | [optional] 

## Example

```python
from appsecapi.models.attacker_config import AttackerConfig

# TODO update the JSON string below
json = "{}"
# create an instance of AttackerConfig from a JSON string
attacker_config_instance = AttackerConfig.from_json(json)
# print the JSON string representation of the object
print(AttackerConfig.to_json())

# convert the object into a dict
attacker_config_dict = attacker_config_instance.to_dict()
# create an instance of AttackerConfig from a dict
attacker_config_from_dict = AttackerConfig.from_dict(attacker_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


