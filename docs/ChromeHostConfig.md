# ChromeHostConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**disable_logging** | **bool** |  | [optional] 

## Example

```python
from appsecapi.models.chrome_host_config import ChromeHostConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ChromeHostConfig from a JSON string
chrome_host_config_instance = ChromeHostConfig.from_json(json)
# print the JSON string representation of the object
print(ChromeHostConfig.to_json())

# convert the object into a dict
chrome_host_config_dict = chrome_host_config_instance.to_dict()
# create an instance of ChromeHostConfig from a dict
chrome_host_config_from_dict = ChromeHostConfig.from_dict(chrome_host_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


