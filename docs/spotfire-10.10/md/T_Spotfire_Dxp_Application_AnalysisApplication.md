# AnalysisApplication Class

| AnalysisApplication Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents the currently running TIBCO Spotfire instance.

            This object can therefore be used to control the running instance, for example

            open files or replace data.
If an analysis file (DXP file) has been opened in the application, an object representing that document is available through Document.
TheAnalysisApplicationevents.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.ApplicationAnalysisApplicationNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[ToolContextAttribute] public abstract class AnalysisApplication : IServiceProvider, IDisposable
```

The AnalysisApplication type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Document](P_Spotfire_Dxp_Application_AnalysisApplication_Document.md) | Gets the analysis document if one such has been opened; otherwise null is returned. |
|   | [DocumentMetadata](P_Spotfire_Dxp_Application_AnalysisApplication_DocumentMetadata.md) | Gets the analysis document metadata. |
|   | [ImportContext](P_Spotfire_Dxp_Application_AnalysisApplication_ImportContext.md) | Get the import context. |
|   | [Toolbox](P_Spotfire_Dxp_Application_AnalysisApplication_Toolbox.md) | Gets the toolbox containing the tools available to the application. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Close](M_Spotfire_Dxp_Application_AnalysisApplication_Close.md) | Closes the currently opened Document, if any. A DocumentClosing event is raised before the document is closed. If the close is not canceled, all close actions added to the ClosingEventArgsT are invoked before the document is closed. |
|   | [CreateDataWriter](M_Spotfire_Dxp_Application_AnalysisApplication_CreateDataWriter.md) | Creates the data writer given the typeId. |
|   | [CreateFileDataSource](M_Spotfire_Dxp_Application_AnalysisApplication_CreateFileDataSource.md) | Creates the file data source from a path. |
|   | [Dispose](M_Spotfire_Dxp_Application_AnalysisApplication_Dispose.md) | Disposes private member resources. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [Exit](M_Spotfire_Dxp_Application_AnalysisApplication_Exit.md) | Instructs this analysis application instance to exit. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetService(Type)](M_Spotfire_Dxp_Application_AnalysisApplication_GetService.md) | Gets the service object of the specified type. |
|   | [GetServiceT](M_Spotfire_Dxp_Application_AnalysisApplication_GetService__1.md) | Gets an instance of the requested service type. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Open(String)](M_Spotfire_Dxp_Application_AnalysisApplication_Open_3.md) | Opens an analysis from the specified file, using the best matching reader. Any currently open document will be closed. |
|   | [Open(DataSource)](M_Spotfire_Dxp_Application_AnalysisApplication_Open.md) | Opens a new document with data loaded from the specified source. Any currently open document will be closed. |
|   | [Open(String, DocumentOpenSettings)](M_Spotfire_Dxp_Application_AnalysisApplication_Open_4.md) | Opens an analysis from the specified file, using the best matching reader. Any currently open document will be closed. |
|   | [Open(DataSource, DocumentOpenSettings)](M_Spotfire_Dxp_Application_AnalysisApplication_Open_1.md) | Opens a new document with data loaded from the specified source. Any currently open document will be closed. |
|   | [Open(LibraryItem, DocumentOpenSettings)](M_Spotfire_Dxp_Application_AnalysisApplication_Open_2.md) | Open the specified analysis or information link from the library. |
|   | [OpenFromLibrary(Guid, DocumentOpenSettings)](M_Spotfire_Dxp_Application_AnalysisApplication_OpenFromLibrary.md) | Obsolete.Opens a library entry given the unique id (GUID) of that entry. |
|   | [OpenFromLibrary(String, String)](M_Spotfire_Dxp_Application_AnalysisApplication_OpenFromLibrary_1.md) | Obsolete.Opens a file from the TIBCO Spotfire Server library with a known name located at a known path. |
|   | [OpenFromLibrary(String, String, DocumentOpenSettings)](M_Spotfire_Dxp_Application_AnalysisApplication_OpenFromLibrary_2.md) | Obsolete.Opens a file from the TIBCO Spotfire Server library with a known name located at a known path. |
|   | [ReapplyStateCore](M_Spotfire_Dxp_Application_AnalysisApplication_ReapplyStateCore.md) | Used for reapplying state in Web Player. |
|   | [Save](M_Spotfire_Dxp_Application_AnalysisApplication_Save.md) | Saves the current loaded document to its last save location. This is not possible if the loaded document was not an analysis file loaded from a file path or from the library. |
|   | [Save(String)](M_Spotfire_Dxp_Application_AnalysisApplication_Save_1.md) | Obsolete.Saves the currently opened Document, if any, to the file given by fileName. |
|   | [Save(String, DocumentSaveSettings)](M_Spotfire_Dxp_Application_AnalysisApplication_Save_2.md) | Obsolete.Saves the currently opened Document, if any, to the file given by fileName. |
|   | [SaveAs(String, DocumentSaveSettings)](M_Spotfire_Dxp_Application_AnalysisApplication_SaveAs_1.md) | Saves the currently loaded document to the specified file name. |
|   | [SaveAs(LibraryItem, String, LibraryItemMetadataSettings, DocumentSaveSettings)](M_Spotfire_Dxp_Application_AnalysisApplication_SaveAs.md) | Saves the currently loaded document to the library with the specified title in the specified folder. |
|   | [SaveCopy(String, DocumentSaveSettings)](M_Spotfire_Dxp_Application_AnalysisApplication_SaveCopy_1.md) | Saves a copy of the currently loaded document to the specified file name. |
|   | [SaveCopy(LibraryItem, String, LibraryItemMetadataSettings, DocumentSaveSettings)](M_Spotfire_Dxp_Application_AnalysisApplication_SaveCopy.md) | Saves a copy of the currently loaded document to the library with the specified title in the specified folder. |
|   | [SaveToLibrary(Guid, DocumentSaveSettings)](M_Spotfire_Dxp_Application_AnalysisApplication_SaveToLibrary.md) | Obsolete.Saves the current document in the TIBCO Spotfire Server Library and overwrites an existing document. This operation can only be used to overwrite an already existing document in the library. |
|   | [SaveToLibrary(String, String, String, String)](M_Spotfire_Dxp_Application_AnalysisApplication_SaveToLibrary_1.md) | Obsolete.Saves the current document in the TIBCO Spotfire Server Library. |
|   | [SaveToLibrary(String, String, String, String, Boolean, DocumentSaveSettings)](M_Spotfire_Dxp_Application_AnalysisApplication_SaveToLibrary_2.md) | Obsolete.Saves the current document in the TIBCO Spotfire Server Library and overwrites an existing document if necessary. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Events

---

|   | Name | Description |
| --- | --- | --- |
|   | [DocumentChanged](E_Spotfire_Dxp_Application_AnalysisApplication_DocumentChanged.md) | Occurs when the Document property has changed. That is, the document has been closed or a new document has been opened. |
|   | [DocumentClosing](E_Spotfire_Dxp_Application_AnalysisApplication_DocumentClosing.md) | Occurs when the Document is closing. All components that listen to events from the document must also listen to this event with handlers that only adds close actions using AddCloseAction(ClosingEventArgsTCloseAction). The typical responsibility of a close action is to tear down views of the document, which includes disposing ExternalEventManagers. |
|   | [DocumentSaving](E_Spotfire_Dxp_Application_AnalysisApplication_DocumentSaving.md) | Raised before the Document is saved. |
|   | [Exiting](E_Spotfire_Dxp_Application_AnalysisApplication_Exiting.md) | Raised before this analysis application instance exits. |
Top
## Extension Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [GetServiceTService](M_Spotfire_Dxp_Framework_Services_Extensions_GetService__1.md) | Convenience generic extension method that calls GetService(Type) and casts the result.(Defined by[Extensions](T_Spotfire_Dxp_Framework_Services_Extensions.md).) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IDisposableDispose](M_Spotfire_Dxp_Application_AnalysisApplication_System_IDisposable_Dispose.md) | Releases resources used by the AnalysisApplication object. |
Top
## Remarks

---
New objects of this type cannot be created. Also, the one and only

            instance of this class is available throughout the entire lifetime of

            the running instance of the application as a service.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)