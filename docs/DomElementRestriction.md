# DomElementRestriction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** |  | [optional] 
**name** | **str** |  | [optional] 
**dom_element_path_type** | **str** |  | [optional] 
**dom_element_path** | **str** |  | [optional] 
**cardinality_min** | **int** |  | [optional] 
**cardinality_max** | **int** |  | [optional] 
**exclusion** | **str** |  | [optional] 
**recursive** | **bool** |  | [optional] 

## Example

```python
from appsecapi.models.dom_element_restriction import DomElementRestriction

# TODO update the JSON string below
json = "{}"
# create an instance of DomElementRestriction from a JSON string
dom_element_restriction_instance = DomElementRestriction.from_json(json)
# print the JSON string representation of the object
print(DomElementRestriction.to_json())

# convert the object into a dict
dom_element_restriction_dict = dom_element_restriction_instance.to_dict()
# create an instance of DomElementRestriction from a dict
dom_element_restriction_from_dict = DomElementRestriction.from_dict(dom_element_restriction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


