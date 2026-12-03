# PageApplyLayout Method (LayoutDefinition)

| PageApplyLayout Method (LayoutDefinition) | Spotfire 15.1 API Reference |
| --- | --- |
Applies the supplied[LayoutDefinition](T_Spotfire_Dxp_Application_Layout_LayoutDefinition.md)to the[Visual](T_Spotfire_Dxp_Application_Visual.md)s in this[Page](T_Spotfire_Dxp_Application_Page.md).Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ApplyLayout( LayoutDefinition layoutDefinition )
```

##### Parameters
layoutDefinitionType:[Spotfire.Dxp.Application.LayoutLayoutDefinition](T_Spotfire_Dxp_Application_Layout_LayoutDefinition.md)The layout to arrange by.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | IflayoutDefinitionis null. |
| ArgumentException | IflayoutDefinitionis empty or unfinished. |
| ArgumentException | IflayoutDefinitioncontains a visual that is not one of the visuals on the page. |
| ArgumentException | IflayoutDefinitiondoes not contain all visuals on the page. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)ApplyLayout Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)