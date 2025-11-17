# BrowserFormLoginConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**use_alf** | **bool** |  | [optional] 
**enable_alf_debug** | **bool** |  | [optional] 
**enable_fallback** | **bool** |  | [optional] 
**delay_before_alf_milliseconds** | **int** |  | [optional] 
**delay_after_alf_milliseconds** | **int** |  | [optional] 
**initial_navigate_event_duration** | **int** |  | [optional] 
**final_delay_event_duration** | **int** |  | [optional] 
**alf_data_file_list** | [**List[AlfDataFile]**](AlfDataFile.md) |  | [optional] 

## Example

```python
from appsecapi.models.browser_form_login_config import BrowserFormLoginConfig

# TODO update the JSON string below
json = "{}"
# create an instance of BrowserFormLoginConfig from a JSON string
browser_form_login_config_instance = BrowserFormLoginConfig.from_json(json)
# print the JSON string representation of the object
print(BrowserFormLoginConfig.to_json())

# convert the object into a dict
browser_form_login_config_dict = browser_form_login_config_instance.to_dict()
# create an instance of BrowserFormLoginConfig from a dict
browser_form_login_config_from_dict = BrowserFormLoginConfig.from_dict(browser_form_login_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


