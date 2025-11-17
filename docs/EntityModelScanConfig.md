# EntityModelScanConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the Scan Config | [optional] [readonly] 
**name** | **str** | The name of the Scan Config | 
**description** | **str** | The description of the Scan Config | [optional] 
**app** | [**App**](App.md) |  | 
**attack_template** | [**AttackTemplate**](AttackTemplate.md) |  | 
**incremental** | **bool** | A flag to enable incremental scanning | [optional] 
**assignment** | [**EngineAssignment**](EngineAssignment.md) |  | [optional] 
**errors** | **List[str]** | A list of errors that detail any current validation failures | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.entity_model_scan_config import EntityModelScanConfig

# TODO update the JSON string below
json = "{}"
# create an instance of EntityModelScanConfig from a JSON string
entity_model_scan_config_instance = EntityModelScanConfig.from_json(json)
# print the JSON string representation of the object
print(EntityModelScanConfig.to_json())

# convert the object into a dict
entity_model_scan_config_dict = entity_model_scan_config_instance.to_dict()
# create an instance of EntityModelScanConfig from a dict
entity_model_scan_config_from_dict = EntityModelScanConfig.from_dict(entity_model_scan_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


