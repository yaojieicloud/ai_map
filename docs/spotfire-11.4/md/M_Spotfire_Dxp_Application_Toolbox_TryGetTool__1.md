# ToolboxTryGetToolT Method

| ToolboxTryGetToolT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the[Tool](T_Spotfire_Dxp_Application_Tool.md)of the specified type.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetTool<T>( out T tool ) where T : Tool
```

##### Parameters
toolType:TThe reference to be set.
##### Type Parameters
T
##### Return Value
Type:Boolean
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Toolbox Class](T_Spotfire_Dxp_Application_Toolbox.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)