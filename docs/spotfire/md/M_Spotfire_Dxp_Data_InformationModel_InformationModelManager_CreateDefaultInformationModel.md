# InformationModelManagerCreateDefaultInformationModel Method

| InformationModelManagerCreateDefaultInformationModel Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a default model for the specified meta data items in a data source.Namespace:[Spotfire.Dxp.Data.InformationModel](N_Spotfire_Dxp_Data_InformationModel.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void CreateDefaultInformationModel( LibraryItem destinationFolder, LibraryItem dataSource, IEnumerable<DataSourceItemPath> itemPaths, LibraryItemMetadataSettings settings, NameConflictStrategy nameConflictStrategy )
```

##### Parameters
destinationFolderType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library folder to save the result in.dataSourceType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The data source in which theitemPathslive.itemPathsType:System.Collections.GenericIEnumerable[DataSourceItemPath](T_Spotfire_Dxp_Data_InformationModel_DataSourceItemPath.md)The items in thedataSourcefor which to create a default model.settingsType:[Spotfire.Dxp.Framework.LibraryLibraryItemMetadataSettings](T_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings.md)The metadata that will be applied to each element that is created.nameConflictStrategyType:[Spotfire.Dxp.Data.InformationModelNameConflictStrategy](T_Spotfire_Dxp_Data_InformationModel_NameConflictStrategy.md)Determines what happens if names of items that are created clashes with existing items in

            the library.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If any of the arguments are null. |
| ArgumentNullException | If any of the paths initemPathsare null. |
| ArgumentException | IfdestinationFolderis not a folder. |
| ArgumentException | IfdataSourceis not a data source. |
| ArgumentException | IfitemPathscontains no paths. |
| ArgumentException | If name conflict resolution is not a valid member of that enum. |
| [CanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_CanceledException.md) | If the user aborts the operation. |
| [InformationModelException](T_Spotfire_Dxp_Data_Exceptions_InformationModelException.md) | If an error occurs in the communication with the server. |

## Remarks

---
The method will recursively create a folder structure matching catalogs, schemas etc. it

            is given. When it finds tables it will create information links containing all the columns

            in those. Procedures will also get an information link each if they return data.

            If the operation is aborted either by the user or by an error, anything created so far will

            remain on the server.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[InformationModelManager Class](T_Spotfire_Dxp_Data_InformationModel_InformationModelManager.md)[Spotfire.Dxp.Data.InformationModel Namespace](N_Spotfire_Dxp_Data_InformationModel.md)