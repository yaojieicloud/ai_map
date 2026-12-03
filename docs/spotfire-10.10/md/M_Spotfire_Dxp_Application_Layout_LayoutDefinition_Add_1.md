# LayoutDefinitionAdd Method (Visual, Single)

| LayoutDefinitionAdd Method (Visual, Single) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds the specified[Visual](T_Spotfire_Dxp_Application_Visual.md)to the current

            section.[BeginStackedSection](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_BeginStackedSection.md)or[BeginSideBySideSection](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_BeginSideBySideSection.md)should be called prior to

            this.Namespace:[Spotfire.Dxp.Application.Layout](N_Spotfire_Dxp_Application_Layout.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LayoutDefinition Class](T_Spotfire_Dxp_Application_Layout_LayoutDefinition.md)Add Overload[Spotfire.Dxp.Application.Layout Namespace](N_Spotfire_Dxp_Application_Layout.md)