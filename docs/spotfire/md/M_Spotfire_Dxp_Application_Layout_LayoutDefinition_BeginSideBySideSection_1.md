# LayoutDefinitionBeginSideBySideSection Method (Single)

| LayoutDefinitionBeginSideBySideSection Method (Single) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a side-by-side (vertical) section that will be

            used for subsequent calls to to[Add(Visual)](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_Add.md)or[Add(Visual, Single)](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_Add_1.md). The section

            should be ended by calling[EndSection](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_EndSection.md).Namespace:[Spotfire.Dxp.Application.Layout](N_Spotfire_Dxp_Application_Layout.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void BeginSideBySideSection( float proportion )
```

##### Parameters
proportionType:SystemSingleThe proportion of this element relative to its siblings. Must be greater than 0.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If another section with the sameOrientationis begun within this section. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LayoutDefinition Class](T_Spotfire_Dxp_Application_Layout_LayoutDefinition.md)BeginSideBySideSection Overload[Spotfire.Dxp.Application.Layout Namespace](N_Spotfire_Dxp_Application_Layout.md)