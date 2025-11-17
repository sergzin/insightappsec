# DomRestrictions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** |  | [optional] 
**name** | **str** |  | [optional] 
**initial_state** | **str** |  | [optional] 
**dom_element_restriction_list** | [**List[DomElementRestriction]**](DomElementRestriction.md) |  | [optional] 
**scope_constraint_list** | [**List[ScopeConstraint]**](ScopeConstraint.md) |  | [optional] 

## Example

```python
from appsecapi.models.dom_restrictions import DomRestrictions

# TODO update the JSON string below
json = "{}"
# create an instance of DomRestrictions from a JSON string
dom_restrictions_instance = DomRestrictions.from_json(json)
# print the JSON string representation of the object
print(DomRestrictions.to_json())

# convert the object into a dict
dom_restrictions_dict = dom_restrictions_instance.to_dict()
# create an instance of DomRestrictions from a dict
dom_restrictions_from_dict = DomRestrictions.from_dict(dom_restrictions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


