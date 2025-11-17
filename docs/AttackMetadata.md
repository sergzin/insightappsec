# AttackMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the attack | [optional] [readonly] 
**type** | **str** | The type of the attack | [optional] [readonly] 
**var_class** | **str** | The class of the attack | [optional] [readonly] 
**description** | **str** | The description of the attack | [optional] [readonly] 

## Example

```python
from appsecapi.models.attack_metadata import AttackMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of AttackMetadata from a JSON string
attack_metadata_instance = AttackMetadata.from_json(json)
# print the JSON string representation of the object
print(AttackMetadata.to_json())

# convert the object into a dict
attack_metadata_dict = attack_metadata_instance.to_dict()
# create an instance of AttackMetadata from a dict
attack_metadata_from_dict = AttackMetadata.from_dict(attack_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


