# LayoutDefinitionBeginSideBySideSection Method (Single)

| LayoutDefinitionBeginSideBySideSection Method (Single) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a side-by-side (vertical) section that will be

            used for subsequent calls to to[Add(Visual)](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_Add.md)or[Add(Visual, Single)](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_Add_1.md). The section

            should be ended by calling[EndSection](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_EndSection.md).Namespace:[Spotfire.Dxp.Application.Layout](N_Spotfire_Dxp_Application_Layout.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LayoutDefinition Class](T_Spotfire_Dxp_Application_Layout_LayoutDefinition.md)BeginSideBySideSection Overload[Spotfire.Dxp.Application.Layout Namespace](N_Spotfire_Dxp_Application_Layout.md)