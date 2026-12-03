# ScriptManagerGetAllScriptsWithName Method

| ScriptManagerGetAllScriptsWithName Method | Spotfire 15.1 API Reference |
| --- | --- |
Get all scripts with the specified name. Utility method to assist with cleanup of redundant scripts. Use this method to get all scripts with the same name;

            Then compare the scripts for equivalence with[IsEquivalentTo(ScriptDefinition)](M_Spotfire_Dxp_Application_Scripting_ScriptDefinition_IsEquivalentTo.md)Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IEnumerable<ScriptDefinition> GetAllScriptsWithName( string scriptName )
```

##### Parameters
scriptNameType:SystemStringThe name of the scripts to find
##### Return Value
Type:IEnumerable[ScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)An enumeration of the scripts stored in this script manager with the name specified.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)