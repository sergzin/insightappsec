# SeleniumConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**listen_for_other_scripts** | **bool** |  | [optional] 
**sequential_selenium_script_playback** | **bool** |  | [optional] 
**selenium_port** | **int** |  | [optional] 
**web_driver_for_html** | **str** |  | [optional] 
**chrome_binary_file_path** | **str** |  | [optional] 
**selenium_file_list** | [**List[SeleniumFile]**](SeleniumFile.md) |  | [optional] 

## Example

```python
from appsecapi.models.selenium_config import SeleniumConfig

# TODO update the JSON string below
json = "{}"
# create an instance of SeleniumConfig from a JSON string
selenium_config_instance = SeleniumConfig.from_json(json)
# print the JSON string representation of the object
print(SeleniumConfig.to_json())

# convert the object into a dict
selenium_config_dict = selenium_config_instance.to_dict()
# create an instance of SeleniumConfig from a dict
selenium_config_from_dict = SeleniumConfig.from_dict(selenium_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


