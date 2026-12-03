# ScriptDefinitionIsEquivalentTo Method

| ScriptDefinitionIsEquivalentTo Method | Spotfire 15.1 API Reference |
| --- | --- |
Determines whether the specified[ScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md), is equivalent to this instance.

            Equivalent is defined by: the script Name, Description, ScriptCode, Language, Parameters, WrapInTransaction

            are all equal. This method does not check the trusted status of the scriptNamespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool IsEquivalentTo( ScriptDefinition other )
```

##### Parameters
otherType:[Spotfire.Dxp.Application.ScriptingScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)The ScriptDefinition to compare with this instance
##### Return Value
Type:Booleantrueif the specified[ScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)is equivalent to this instance; otherwise,false.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScriptDefinition Class](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)