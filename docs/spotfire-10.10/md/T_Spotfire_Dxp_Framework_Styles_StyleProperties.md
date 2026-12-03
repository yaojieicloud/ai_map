# StyleProperties Class

| StyleProperties Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A collection of properties describing the styles of a user interface element.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.StylesStylePropertiesNamespace:[Spotfire.Dxp.Framework.Styles](N_Spotfire_Dxp_Framework_Styles.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class StyleProperties
```

The StyleProperties type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [BackgroundColor](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BackgroundColor.md) | Gets the background color. |
|   | [BorderBottomColor](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderBottomColor.md) | Gets the border bottom color. |
|   | [BorderBottomLeftRadius](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderBottomLeftRadius.md) | Gets the border bottom left radius. |
|   | [BorderBottomRightRadius](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderBottomRightRadius.md) | Gets the border bottom right radius. |
|   | [BorderBottomWidth](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderBottomWidth.md) | Gets the bottom border width. |
|   | [BorderLeftColor](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderLeftColor.md) | Gets the border left color. |
|   | [BorderLeftWidth](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderLeftWidth.md) | Gets the left border width. |
|   | [BorderRightColor](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderRightColor.md) | Gets the border right color. |
|   | [BorderRightWidth](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderRightWidth.md) | Gets the right border width. |
|   | [BorderStyle](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderStyle.md) | Gets the border style. |
|   | [BorderTopColor](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderTopColor.md) | Gets the border top color. |
|   | [BorderTopLeftRadius](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderTopLeftRadius.md) | Gets the top left border radius. |
|   | [BorderTopRightRadius](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderTopRightRadius.md) | Gets the border top right radius. |
|   | [BorderTopWidth](P_Spotfire_Dxp_Framework_Styles_StyleProperties_BorderTopWidth.md) | Gets the top border width. |
|   | [Color](P_Spotfire_Dxp_Framework_Styles_StyleProperties_Color.md) | Gets the color. |
|   | [FontFamily](P_Spotfire_Dxp_Framework_Styles_StyleProperties_FontFamily.md) | Gets the font family name. |
|   | [FontSize](P_Spotfire_Dxp_Framework_Styles_StyleProperties_FontSize.md) | Gets the size of the font. |
|   | [FontStyle](P_Spotfire_Dxp_Framework_Styles_StyleProperties_FontStyle.md) | Gets the font style. |
|   | [FontWeight](P_Spotfire_Dxp_Framework_Styles_StyleProperties_FontWeight.md) | Gets the font weight. |
|   | [MarginBottom](P_Spotfire_Dxp_Framework_Styles_StyleProperties_MarginBottom.md) | Gets the bottom margin. |
|   | [MarginLeft](P_Spotfire_Dxp_Framework_Styles_StyleProperties_MarginLeft.md) | Gets the left margin. |
|   | [MarginRight](P_Spotfire_Dxp_Framework_Styles_StyleProperties_MarginRight.md) | Gets the right margin. |
|   | [MarginTop](P_Spotfire_Dxp_Framework_Styles_StyleProperties_MarginTop.md) | Gets the top margin. |
|   | [PaddingBottom](P_Spotfire_Dxp_Framework_Styles_StyleProperties_PaddingBottom.md) | Gets the bottom padding. |
|   | [PaddingLeft](P_Spotfire_Dxp_Framework_Styles_StyleProperties_PaddingLeft.md) | Gets the left padding. |
|   | [PaddingRight](P_Spotfire_Dxp_Framework_Styles_StyleProperties_PaddingRight.md) | Gets the right padding. |
|   | [PaddingTop](P_Spotfire_Dxp_Framework_Styles_StyleProperties_PaddingTop.md) | Gets the top padding. |
|   | [SecondaryColor](P_Spotfire_Dxp_Framework_Styles_StyleProperties_SecondaryColor.md) | Gets the secondary color. Used when rendering labels etc. on graphical elements (bars, lines, etc.) when the Color has worse contrast to the background. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ToInlineCss](M_Spotfire_Dxp_Framework_Styles_StyleProperties_ToInlineCss.md) | Creates a string containing the CSS corrsponding to the current property values. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Extension Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateFont](M_Spotfire_Dxp_Framework_Styles_DrawingStyleExtensions_CreateFont.md) | Creates a font from current settings.(Defined by[DrawingStyleExtensions](T_Spotfire_Dxp_Framework_Styles_DrawingStyleExtensions.md).) |
|   | [GetEffectiveBackgroundColor](M_Spotfire_Dxp_Framework_Styles_DrawingStyleExtensions_GetEffectiveBackgroundColor.md) | Gets a suitable color to use for painting the background. Use this to render the background of an element that does not support transparency. This method is typically only relevant for Forms based implementations of views for CustomVisuals etc. If your view is based on HTML and Javascript (that is, derived from CustomVisualView) you can just leave your background transparent to use the theme color of the page.(Defined by[DrawingStyleExtensions](T_Spotfire_Dxp_Framework_Styles_DrawingStyleExtensions.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Styles Namespace](N_Spotfire_Dxp_Framework_Styles.md)