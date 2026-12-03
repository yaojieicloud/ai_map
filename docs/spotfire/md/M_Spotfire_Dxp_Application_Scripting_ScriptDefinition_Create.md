# ScriptDefinitionCreate Method

| ScriptDefinitionCreate Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a new instance of the[ScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)class. A ScriptDefinition object created by this method

            will not be trusted for all users until it is saved by a member of the ScriptAuthor group. Once created,

            the ScriptDefinition object defines the script, but it will not be stored in the document until it is added

            to the[ScriptManager](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md), by calling[AddScriptDefinition(ScriptDefinition)](M_Spotfire_Dxp_Application_Scripting_ScriptManager_AddScriptDefinition.md),

            or by using the returned ScriptDefinition object to create a new[HtmlTextAreaScript](T_Spotfire_Dxp_Application_Scripting_HtmlTextAreaScript.md)and calling[Add(HtmlTextAreaScript)](M_Spotfire_Dxp_Application_Scripting_HtmlTextAreaScriptCollection_Add.md)on an[Scripts](P_Spotfire_Dxp_Application_Visuals_HtmlTextArea_Scripts.md)instance.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static ScriptDefinition Create( string name, string description, string scriptCode, ScriptLanguage language, ScriptParameterCollection parameters, bool wrapInTransaction )
```

##### Parameters
nameType:SystemStringThe name of the scriptdescriptionType:SystemStringThe description of the scriptscriptCodeType:SystemStringThe code of the scriptlanguageType:[Spotfire.Dxp.Application.ScriptingScriptLanguage](T_Spotfire_Dxp_Application_Scripting_ScriptLanguage.md)The[ScriptLanguage](T_Spotfire_Dxp_Application_Scripting_ScriptLanguage.md)used by the scriptparametersType:[Spotfire.Dxp.Application.ScriptingScriptParameterCollection](T_Spotfire_Dxp_Application_Scripting_ScriptParameterCollection.md)The[ScriptParameterCollection](T_Spotfire_Dxp_Application_Scripting_ScriptParameterCollection.md)containing the definitions of the script parameterswrapInTransactionType:SystemBooleanSet this totrueif this script should be wrapped in a transaction.

            Only has an effect if the Script Language is IronPython
##### Return Value
Type:[ScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)A newly created[ScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)object.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScriptDefinition Class](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)