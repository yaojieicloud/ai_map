# DrawingStyleExtensionsGetEffectiveBackgroundColor Method

| DrawingStyleExtensionsGetEffectiveBackgroundColor Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a suitable color to use for painting the background. Use this to render the background of an element that does not support transparency.

            This method is typically only relevant for Forms based implementations of views for CustomVisuals etc. If your view is based on HTML and 

            Javascript (that is, derived from CustomVisualView) you can just leave your background transparent to use the theme color of the page.Namespace:[Spotfire.Dxp.Framework.Styles](N_Spotfire_Dxp_Framework_Styles.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static Color GetEffectiveBackgroundColor( this StyleProperties thisStyleProperties )
```

##### Parameters
thisStylePropertiesType:[Spotfire.Dxp.Framework.StylesStyleProperties](T_Spotfire_Dxp_Framework_Styles_StyleProperties.md)The style properties.
##### Return Value
Type:ColorA color.
##### Usage Note
In Visual Basic and C#, you can call this method as an instance method on any object of type[StyleProperties](T_Spotfire_Dxp_Framework_Styles_StyleProperties.md). When you use instance method syntax to call this method, omit the first parameter. For more information, seeExtension Methods (Visual Basic)orExtension Methods (C# Programming Guide).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DrawingStyleExtensions Class](T_Spotfire_Dxp_Framework_Styles_DrawingStyleExtensions.md)[Spotfire.Dxp.Framework.Styles Namespace](N_Spotfire_Dxp_Framework_Styles.md)