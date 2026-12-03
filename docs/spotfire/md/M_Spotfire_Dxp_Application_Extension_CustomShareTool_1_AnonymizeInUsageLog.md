# CustomShareToolTContextAnonymizeInUsageLog Method

| CustomShareToolTContextAnonymizeInUsageLog Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a value indicating whether this tool's name should be anonymized in the usage log (default totrue).

            Override this method and returnfalseto disable anonymization.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual bool AnonymizeInUsageLog()
```

##### Return Value
Type:BooleanWhether the tool name should be anonymized.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[CustomShareToolTContext Class](T_Spotfire_Dxp_Application_Extension_CustomShareTool_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)