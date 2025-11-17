# ValidationErrors


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** | A description of the type of error based on HTTP status code | [optional] [readonly] 
**message** | **str** | A description of the error | [optional] [readonly] 
**error_code** | **str** | An optional code which may help support indicate the underlying cause of the error | [optional] [readonly] 
**errors** | [**List[ValidationError]**](ValidationError.md) | A list of validation errors, when the HTTP status code is 422 | [optional] 

## Example

```python
from appsecapi.models.validation_errors import ValidationErrors

# TODO update the JSON string below
json = "{}"
# create an instance of ValidationErrors from a JSON string
validation_errors_instance = ValidationErrors.from_json(json)
# print the JSON string representation of the object
print(ValidationErrors.to_json())

# convert the object into a dict
validation_errors_dict = validation_errors_instance.to_dict()
# create an instance of ValidationErrors from a dict
validation_errors_from_dict = ValidationErrors.from_dict(validation_errors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


