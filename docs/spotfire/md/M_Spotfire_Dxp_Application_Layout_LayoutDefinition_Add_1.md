# LayoutDefinitionAdd Method (Visual, Single)

| LayoutDefinitionAdd Method (Visual, Single) | Spotfire 15.1 API Reference |
| --- | --- |
Adds the specified[Visual](T_Spotfire_Dxp_Application_Visual.md)to the current

            section.[BeginStackedSection](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_BeginStackedSection.md)or[BeginSideBySideSection](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_BeginSideBySideSection.md)should be called prior to

            this.Namespace:[Spotfire.Dxp.Application.Layout](N_Spotfire_Dxp_Application_Layout.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Add( Visual visual, float proportion )
```

##### Parameters
visualType:[Spotfire.Dxp.ApplicationVisual](T_Spotfire_Dxp_Application_Visual.md)The[Visual](T_Spotfire_Dxp_Application_Visual.md)to be added.proportionType:SystemSingleThe proportion of this element relative to its siblings. Must be greater than 0.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If this method is called before any section is created. |
| ArgumentNullException | Ifvisualis null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LayoutDefinition Class](T_Spotfire_Dxp_Application_Layout_LayoutDefinition.md)Add Overload[Spotfire.Dxp.Application.Layout Namespace](N_Spotfire_Dxp_Application_Layout.md)