# InformationLinkDataSource Constructor (String, IListInformationLinkParameter, String)

| InformationLinkDataSource Constructor (String, IListInformationLinkParameter, String) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Initializes a new instance of the[InformationLinkDataSource](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md)class.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use the overload with a Guid id instead.")] public InformationLinkDataSource( string informationLinkId, IList<InformationLinkParameter> parameters, string documentTitle )
```

##### Parameters
informationLinkIdType:SystemStringThe unique identifier for the information link.parametersType:System.Collections.GenericIList[InformationLinkParameter](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)A list of parameters that are applied when executing the information link.

            Parameters for elements that are not included in the information link will be ignored. If prompting is not enabled, the parameters

            will be applied unchanged. Otherwise, a parameter is used as default value in a prompt step if the target element is the same.

            Parameters for other elements not included in any prompt steps are applied unchanged (also in the prompt steps).

            The parameters are persisted with the data source when saving an analysis, and are re-applied when opening the same analysis.

            See[InformationLinkParameter](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)for a description on how to create a parameter.

            This argument is optional and may be set to
```csharp
null
```
.documentTitleType:SystemStringThe document title, overriding the default derived from the name of the information link,
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[InformationLinkDataSource Class](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md)InformationLinkDataSource Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)