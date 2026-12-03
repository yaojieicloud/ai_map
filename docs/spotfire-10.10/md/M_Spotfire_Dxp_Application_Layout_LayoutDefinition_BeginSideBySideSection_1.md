# LayoutDefinitionBeginSideBySideSection Method (Single)

| LayoutDefinitionBeginSideBySideSection Method (Single) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a side-by-side (vertical) section that will be

            used for subsequent calls to to[Add(Visual)](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_Add.md)or[Add(Visual, Single)](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_Add_1.md). The section

            should be ended by calling[EndSection](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_EndSection.md).Namespace:[Spotfire.Dxp.Application.Layout](N_Spotfire_Dxp_Application_Layout.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LayoutDefinition Class](T_Spotfire_Dxp_Application_Layout_LayoutDefinition.md)BeginSideBySideSection Overload[Spotfire.Dxp.Application.Layout Namespace](N_Spotfire_Dxp_Application_Layout.md)