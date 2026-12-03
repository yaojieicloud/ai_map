# PromptServicePrompt Method

| PromptServicePrompt Method | Spotfire 15.1 API Reference |
| --- | --- |
Prompts the user for input by showing a modal dialog operating

            on the specifiedpromptModel. A view of typeFormmust previously have been

            registered for the type of the specifiedpromptModelby overriding[RegisterViews(AddInViewRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterViews.md).Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PromptService Class](T_Spotfire_Dxp_Framework_ApplicationModel_PromptService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)