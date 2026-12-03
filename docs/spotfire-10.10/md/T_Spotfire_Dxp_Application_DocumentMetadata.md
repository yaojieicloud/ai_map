# DocumentMetadata Class

| DocumentMetadata Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Provides access to metadata for the currently opened[Document](T_Spotfire_Dxp_Application_Document.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.ApplicationDocumentMetadataNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)