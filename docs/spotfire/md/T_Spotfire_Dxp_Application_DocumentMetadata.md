# DocumentMetadata Class

| DocumentMetadata Class | Spotfire 15.1 API Reference |
| --- | --- |
Provides access to metadata for the currently opened[Document](T_Spotfire_Dxp_Application_Document.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.ApplicationDocumentMetadataNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public class DocumentMetadata
```

The DocumentMetadata type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [FileNameUsedBySave](P_Spotfire_Dxp_Application_DocumentMetadata_FileNameUsedBySave.md) | Gets the current file name used by save operations initiated by the user. |
|   | [IsDirty](P_Spotfire_Dxp_Application_DocumentMetadata_IsDirty.md) | Returns true if the document has been changed since it was last saved. |
|   | [LibraryItemUsedBySave](P_Spotfire_Dxp_Application_DocumentMetadata_LibraryItemUsedBySave.md) | Gets the library item that the analysis was last saved to in the library; otherwise null. |
|   | [LoadedFromFileName](P_Spotfire_Dxp_Application_DocumentMetadata_LoadedFromFileName.md) | Gets the file name that the analysis was opened from; otherwise null. |
|   | [LoadedFromLibraryItem](P_Spotfire_Dxp_Application_DocumentMetadata_LoadedFromLibraryItem.md) | Gets the library item that the analysis was opened from; otherwise null. |
|   | [LoadedFromLibraryPath](P_Spotfire_Dxp_Application_DocumentMetadata_LoadedFromLibraryPath.md) | Gets the library path that the analysis was opened from; otherwise null. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)