# DrawingStyleExtensionsCreateFont Method

| DrawingStyleExtensionsCreateFont Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Creates a font from current settings.Namespace:[Spotfire.Dxp.Framework.Styles](N_Spotfire_Dxp_Framework_Styles.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will not work on Linux. Please use CreateFontMetadata instead.")] public static Font CreateFont( this StyleProperties styleProperties )
```

##### Parameters
stylePropertiesType:[Spotfire.Dxp.Framework.StylesStyleProperties](T_Spotfire_Dxp_Framework_Styles_StyleProperties.md)The style properties.
##### Return Value
Type:FontA font. Caller is responsible for disposing it when done.
##### Usage Note
In Visual Basic and C#, you can call this method as an instance method on any object of type[StyleProperties](T_Spotfire_Dxp_Framework_Styles_StyleProperties.md). When you use instance method syntax to call this method, omit the first parameter. For more information, seeExtension Methods (Visual Basic)orExtension Methods (C# Programming Guide).
## Version Information

---

##### 
Supported in: 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5
## See Also

---

##### Reference
[DrawingStyleExtensions Class](T_Spotfire_Dxp_Framework_Styles_DrawingStyleExtensions.md)[Spotfire.Dxp.Framework.Styles Namespace](N_Spotfire_Dxp_Framework_Styles.md)