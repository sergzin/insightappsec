# ChatbotConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | [optional] 
**open_ui_selector** | **str** |  | [optional] 
**open_ui_text** | **str** |  | [optional] 
**open_ui_max_wait_ms** | **int** |  | [optional] 
**prompt_value** | **str** |  | [optional] 
**prompt_selector** | **str** |  | [optional] 
**prompt_text** | **str** |  | [optional] 
**submit_selector** | **str** |  | [optional] 
**submit_text** | **str** |  | [optional] 
**response_selector** | **str** |  | [optional] 
**response_min_wait_ms** | **int** |  | [optional] 
**response_max_wait_ms** | **int** |  | [optional] 
**response_inactivity_ms** | **int** |  | [optional] 
**response_ignore_regex** | **str** |  | [optional] 
**response_min_length** | **int** |  | [optional] 
**show_in_browser** | **bool** |  | [optional] 
**macro_file** | [**MacroFile1**](MacroFile1.md) |  | [optional] 

## Example

```python
from appsecapi.models.chatbot_config import ChatbotConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ChatbotConfig from a JSON string
chatbot_config_instance = ChatbotConfig.from_json(json)
# print the JSON string representation of the object
print(ChatbotConfig.to_json())

# convert the object into a dict
chatbot_config_dict = chatbot_config_instance.to_dict()
# create an instance of ChatbotConfig from a dict
chatbot_config_from_dict = ChatbotConfig.from_dict(chatbot_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


