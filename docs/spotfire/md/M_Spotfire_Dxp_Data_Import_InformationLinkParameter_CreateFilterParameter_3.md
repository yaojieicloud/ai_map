# InformationLinkParameterCreateFilterParameter Method (String, String, Object, String)

| InformationLinkParameterCreateFilterParameter Method (String, String, Object, String) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Creates a newInformationLinkParameterrepresenting a filter parameter.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[InformationLinkParameter Class](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)CreateFilterParameter Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)