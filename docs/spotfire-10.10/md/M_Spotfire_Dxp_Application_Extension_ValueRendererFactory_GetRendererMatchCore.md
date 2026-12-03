# ValueRendererFactoryGetRendererMatchCore Method

| ValueRendererFactoryGetRendererMatchCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to indicate whether the created value renderer

            can support the specified content type and data type.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected abstract float GetRendererMatchCore( DataValueProperties dataValueProperties )
```

##### Parameters
dataValuePropertiesType:[Spotfire.Dxp.DataDataValueProperties](T_Spotfire_Dxp_Data_DataValueProperties.md)Properties for the values that will

            be rendered. (Content type and data type.)
##### Return Value
Type:SingleA floating point value between 0 and 100 inclusively, indicating how 

            well the specified content type and data type are supported.
100 = this factory produces renderers which are a perfect match for this content type and data type75 = returned by the built-in bitmap and link renderer (if appropriate)50 = returned by the built-in default renderer, regardless of content type or data type25 = value returned by built-in renderers, if the content type and data type may be rendered, but the renderer isn't particularly well suited0 = the content type/data type is not supported For example, a custom image renderer which is better suited than the built-in Bitmap renderer for rendering a certain content type should return a value higher than 75.0f.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ValueRendererFactory Class](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)