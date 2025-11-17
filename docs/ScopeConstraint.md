# ScopeConstraint


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | [optional] 
**method** | **str** |  | [optional] 
**match_criteria** | **str** |  | [optional] 
**exclusion** | **str** |  | [optional] 
**http_parameter_list** | [**List[HttpParameter]**](HttpParameter.md) |  | [optional] 

## Example

```python
from appsecapi.models.scope_constraint import ScopeConstraint

# TODO update the JSON string below
json = "{}"
# create an instance of ScopeConstraint from a JSON string
scope_constraint_instance = ScopeConstraint.from_json(json)
# print the JSON string representation of the object
print(ScopeConstraint.to_json())

# convert the object into a dict
scope_constraint_dict = scope_constraint_instance.to_dict()
# create an instance of ScopeConstraint from a dict
scope_constraint_from_dict = ScopeConstraint.from_dict(scope_constraint_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


