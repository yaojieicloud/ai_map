# HtmlTextAreaScriptCollectionRemove Method

| HtmlTextAreaScriptCollectionRemove Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes a script from the collection.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Remove( HtmlTextAreaScript script )
```

##### Parameters
scriptType:[Spotfire.Dxp.Application.ScriptingHtmlTextAreaScript](T_Spotfire_Dxp_Application_Scripting_HtmlTextAreaScript.md)The script to remove.
##### Return Value
Type:Booleantrueifscriptis successfully removed; otherwisefalse.

            This method also returnsfalseifscriptwas not found in the collection.
##### Implements
ICollectionTRemove(T)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[HtmlTextAreaScriptCollection Class](T_Spotfire_Dxp_Application_Scripting_HtmlTextAreaScriptCollection.md)[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)