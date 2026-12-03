# InformationLinkParameterCreateFilterParameter Method (String, String, Object, String)

| InformationLinkParameterCreateFilterParameter Method (String, String, Object, String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Creates a newInformationLinkParameterrepresenting a filter parameter.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use the overload with a Guid elementId instead.")] public static InformationLinkParameter CreateFilterParameter( string elementId, string expression, Object[] values, string dataType )
```

##### Parameters
elementIdType:SystemStringThe element id.expressionType:SystemStringThe expression.valuesType:SystemObjectThe values.dataTypeType:SystemStringType data type, one of String, Integer, Real, Date, Time, DateTime, Clob or Blob.
##### Return Value
Type:[InformationLinkParameter](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)A newInformationLinkParameter.
## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[InformationLinkParameter Class](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)CreateFilterParameter Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)