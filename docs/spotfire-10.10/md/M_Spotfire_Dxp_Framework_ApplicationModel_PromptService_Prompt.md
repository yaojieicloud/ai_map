# PromptServicePrompt Method

| PromptServicePrompt Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Prompts the user for input by showing a modal dialog operating

            on the specifiedpromptModel. A view of typeFormmust previously have been

            registered for the type of the specifiedpromptModelby overriding[RegisterViews(AddInViewRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterViews.md).Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PromptService Class](T_Spotfire_Dxp_Framework_ApplicationModel_PromptService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)