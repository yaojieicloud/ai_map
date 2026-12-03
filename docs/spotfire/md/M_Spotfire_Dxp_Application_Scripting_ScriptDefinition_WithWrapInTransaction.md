# ScriptDefinitionWithWrapInTransaction Method

| ScriptDefinitionWithWrapInTransaction Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a copy of this[ScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)instance with an updated wrapInTransaction flag. Can be chained with other

            .With methods. i.e.
```csharp
var newScriptDefinition = oldScriptDefinition.WithName("New Name").WithWrapInTransaction(false);
```
Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ScriptDefinition WithWrapInTransaction( bool wrapInTransaction )
```

##### Parameters
wrapInTransactionType:SystemBooleanThe updated wrapInTransaction flag
##### Return Value
Type:[ScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)A copy of this ScriptDefinition object with an updated wrapInTransaction flag
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScriptDefinition Class](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)