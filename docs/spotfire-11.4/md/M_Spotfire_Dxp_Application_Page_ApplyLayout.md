# PageApplyLayout Method (LayoutDefinition)

| PageApplyLayout Method (LayoutDefinition) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Applies the supplied[LayoutDefinition](T_Spotfire_Dxp_Application_Layout_LayoutDefinition.md)to the[Visual](T_Spotfire_Dxp_Application_Visual.md)s in this[Page](T_Spotfire_Dxp_Application_Page.md).Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)ApplyLayout Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)