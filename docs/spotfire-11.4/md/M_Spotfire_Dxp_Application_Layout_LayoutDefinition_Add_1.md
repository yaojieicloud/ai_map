# LayoutDefinitionAdd Method (Visual, Single)

| LayoutDefinitionAdd Method (Visual, Single) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds the specified[Visual](T_Spotfire_Dxp_Application_Visual.md)to the current

            section.[BeginStackedSection](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_BeginStackedSection.md)or[BeginSideBySideSection](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_BeginSideBySideSection.md)should be called prior to

            this.Namespace:[Spotfire.Dxp.Application.Layout](N_Spotfire_Dxp_Application_Layout.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LayoutDefinition Class](T_Spotfire_Dxp_Application_Layout_LayoutDefinition.md)Add Overload[Spotfire.Dxp.Application.Layout Namespace](N_Spotfire_Dxp_Application_Layout.md)