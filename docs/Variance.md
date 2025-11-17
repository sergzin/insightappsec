# Variance

Evidence found that indicates the presence of a Vulnerability

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the Variance | [optional] [readonly] 
**original_value** | **str** | The value of a variable prior to being attacked | [optional] [readonly] 
**original_exchange** | [**Exchange**](Exchange.md) |  | [optional] 
**module** | [**ReadOnlyIdResource**](ReadOnlyIdResource.md) |  | [optional] 
**attack** | [**StringReferenceResource**](StringReferenceResource.md) |  | [optional] 
**attack_value** | **str** | The value of a variable used to attack | [optional] [readonly] 
**message** | **str** | A message that may highlight the result of the attack | [optional] [readonly] 
**proof** | **str** | A proof that may highlight the result of the attack | [optional] [readonly] 
**references** | **Dict[str, str]** | ${public-api.docs.models.vulnerability.properties.variance.references} | [optional] [readonly] 
**attack_exchanges** | [**List[Exchange]**](Exchange.md) | The HTTP exchange executed as part of the attack | [optional] 
**proof_description** | **str** | A description of the proof that may highlight the result of the attack | [optional] [readonly] 

## Example

```python
from appsecapi.models.variance import Variance

# TODO update the JSON string below
json = "{}"
# create an instance of Variance from a JSON string
variance_instance = Variance.from_json(json)
# print the JSON string representation of the object
print(Variance.to_json())

# convert the object into a dict
variance_dict = variance_instance.to_dict()
# create an instance of Variance from a dict
variance_from_dict = Variance.from_dict(variance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


