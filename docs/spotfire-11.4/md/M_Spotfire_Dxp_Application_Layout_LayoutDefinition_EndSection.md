# LayoutDefinitionEndSection Method

| LayoutDefinitionEndSection Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Ends the current section. All sections must be ended.Namespace:[Spotfire.Dxp.Application.Layout](N_Spotfire_Dxp_Application_Layout.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LayoutDefinition Class](T_Spotfire_Dxp_Application_Layout_LayoutDefinition.md)[Spotfire.Dxp.Application.Layout Namespace](N_Spotfire_Dxp_Application_Layout.md)