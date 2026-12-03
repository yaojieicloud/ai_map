# DrawingStyleExtensionsGetEffectiveBackgroundColor Method

| DrawingStyleExtensionsGetEffectiveBackgroundColor Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a suitable color to use for painting the background. Use this to render the background of an element that does not support transparency.

            This method is typically only relevant for Forms based implementations of views for CustomVisuals etc. If your view is based on HTML and 

            Javascript (that is, derived from CustomVisualView) you can just leave your background transparent to use the theme color of the page.Namespace:[Spotfire.Dxp.Framework.Styles](N_Spotfire_Dxp_Framework_Styles.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static Color GetEffectiveBackgroundColor( this StyleProperties styleProperties )
```

##### Parameters
stylePropertiesType:[Spotfire.Dxp.Framework.StylesStyleProperties](T_Spotfire_Dxp_Framework_Styles_StyleProperties.md)The style properties.
##### Return Value
Type:ColorA color.
##### Usage Note
In Visual Basic and C#, you can call this method as an instance method on any object of type[StyleProperties](T_Spotfire_Dxp_Framework_Styles_StyleProperties.md). When you use instance method syntax to call this method, omit the first parameter. For more information, seeExtension Methods (Visual Basic)orExtension Methods (C# Programming Guide).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DrawingStyleExtensions Class](T_Spotfire_Dxp_Framework_Styles_DrawingStyleExtensions.md)[Spotfire.Dxp.Framework.Styles Namespace](N_Spotfire_Dxp_Framework_Styles.md)