# PromptServicePrompt Method

| PromptServicePrompt Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Prompts the user for input by showing a modal dialog operating

            on the specifiedpromptModel. A view of typeFormmust previously have been

            registered for the type of the specifiedpromptModelby overriding[RegisterViews(AddInViewRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterViews.md).Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public PromptResult Prompt( Object promptModel )
```

##### Parameters
promptModelType:SystemObjectThe model object that shall operated on by 

            the dialog that interacts with the user.
##### Return Value
Type:[PromptResult](T_Spotfire_Dxp_Framework_ApplicationModel_PromptResult.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If prompting is not allowed or if the[ViewRegistry](T_Spotfire_Dxp_Framework_ApplicationModel_ViewRegistry.md)does not have a registered view for the specifiedpromptModel. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PromptService Class](T_Spotfire_Dxp_Framework_ApplicationModel_PromptService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)