# InformationLinkDataSourceParameters Property

| InformationLinkDataSourceParameters Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a list of parameters that are applied when executing the information link.

            Parameters for elements that are not included in the information link will be ignored. If prompting is enabled a parameter

            is used as default value in a prompt step if the target element is the same. If prompting is not enabled, the parameters

            will be applied unchanged, unless prompt values were saved in the document previously.

            Parameters for elements not included in any prompt steps are applied unchanged (also in the prompt steps).

            The parameters are persisted with the data source when saving an analysis, and are re-applied when opening the same analysis.

            See[InformationLinkParameter](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)for a description on how to create a parameter.

            This argument is optional and may be set to
```csharp
null
```
.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IList<InformationLinkParameter> Parameters { get; set; }
```

##### Property Value
Type:IList[InformationLinkParameter](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)The parameters.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[InformationLinkDataSource Class](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)