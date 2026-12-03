# LayoutDefinitionEndSection Method

| LayoutDefinitionEndSection Method | Spotfire 15.1 API Reference |
| --- | --- |
Ends the current section. All sections must be ended.Namespace:[Spotfire.Dxp.Application.Layout](N_Spotfire_Dxp_Application_Layout.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void EndSection()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If no section has started or if there is no visual at all in this or at least one children section. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LayoutDefinition Class](T_Spotfire_Dxp_Application_Layout_LayoutDefinition.md)[Spotfire.Dxp.Application.Layout Namespace](N_Spotfire_Dxp_Application_Layout.md)