# ScaleLabelsSetLevelSettings Method

| ScaleLabelsSetLevelSettings Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the scale value renderer type for a hierarchy level on a categorical axis.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void SetLevelSettings( string expressionDisplayName, TypeIdentifier typeId )
```

##### Parameters
expressionDisplayNameType:SystemStringThe display name of the expression to be rendered.typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type id for the renderer.
## Remarks

---
This feature will only have effect on the following axes: Bar chart x axis,

            Line chart x axis, Combination Chart x axis, Scatter plot x and y axes and Heat map x 

            and y axes, and Cross Table horizontal and vertical axes. For the Cross Table the size

            can not be set via this API. Instead use the setters for cell and header size avaiable 

            on the Cross Table plot itself. For the case when the axis can be both continuous and 

            categorical, the feature will only have effect when the axis is in categorical mode.
## Examples

---
The way to set a renderer and interact with its settings, assuming that there is an expression

            with display name "Images" on the current axis, is as follows:
```csharp
axis.ScaleLabels.SetLevelSettings("Images", ValueRendererTypeIdentifiers.BitmapRenderer); axis.ScaleLabels["Images"].Size = 40;
```
and in a more complicated case where the developer needs to use a custom renderer

            and also interact with its settings:
```csharp
axis.ScaleLabels.SetLevelSettings("Images", MyValueRendererTypeIdentifiers.MyValueRenderer); axis.ScaleLabels["Images"].Size = 40; MyValueRendererSettings mySettings = (MyValueRendererSettings)axis.ScaleLabels["Images"].RendererSettings; mySettings.MyBestProperty = "Good";
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ScaleLabels Class](T_Spotfire_Dxp_Application_Visuals_ScaleLabels.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)