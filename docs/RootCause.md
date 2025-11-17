# RootCause

A descriptor for the location of the Vulnerability

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | The URL | [optional] [readonly] 
**parameter** | **str** | The parameter from the URL | [optional] [readonly] 
**method** | **str** | The HTTP method | [optional] [readonly] 

## Example

```python
from appsecapi.models.root_cause import RootCause

# TODO update the JSON string below
json = "{}"
# create an instance of RootCause from a JSON string
root_cause_instance = RootCause.from_json(json)
# print the JSON string representation of the object
print(RootCause.to_json())

# convert the object into a dict
root_cause_dict = root_cause_instance.to_dict()
# create an instance of RootCause from a dict
root_cause_from_dict = RootCause.from_dict(root_cause_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


