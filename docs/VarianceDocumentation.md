# VarianceDocumentation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**references** | **Dict[str, str]** | Reference to CWE (Common Weakness Enumeration)/CVE (Common Vulnerability Enumeration) documentation | [optional] [readonly] 
**description** | **str** | The vulnerability description | [optional] [readonly] 
**recommendation** | **str** | How to fix or prevent the vulnerability | [optional] [readonly] 
**id** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.variance_documentation import VarianceDocumentation

# TODO update the JSON string below
json = "{}"
# create an instance of VarianceDocumentation from a JSON string
variance_documentation_instance = VarianceDocumentation.from_json(json)
# print the JSON string representation of the object
print(VarianceDocumentation.to_json())

# convert the object into a dict
variance_documentation_dict = variance_documentation_instance.to_dict()
# create an instance of VarianceDocumentation from a dict
variance_documentation_from_dict = VarianceDocumentation.from_dict(variance_documentation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


