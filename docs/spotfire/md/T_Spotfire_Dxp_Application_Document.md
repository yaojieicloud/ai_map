# Document Class

| Document Class | Spotfire 15.1 API Reference |
| --- | --- |
A document opened in a running instance of Spotfire is referred to 

            as an Analysis Document. The document not only contains a series of

            metadata information (see[DocumentMetadata](T_Spotfire_Dxp_Application_DocumentMetadata.md)), but it

            also contains references to the data itself 

            (see[DataManager](T_Spotfire_Dxp_Data_DataManager.md)), and to various other

            components being part of the document, such as[pages](T_Spotfire_Dxp_Application_PageCollection.md),[filterings](T_Spotfire_Dxp_Application_Filters_FilteringSchemeCollection.md),[bookmarks](T_Spotfire_Dxp_Application_BookmarkCollection.md), etc.
As soon as data has been opened in Spotfire, an instance of this class can be accessed through the Document property of the AnalysisApplication. This is regardless of whether the data was opened through the user interface or programmatically. Hence, new instances of this class cannot be created through calls to the constructor.

When a document is opened in Spotfire using the user interface, the document will be automatically configured to be ready for use. This includes creation of a new page and adding a default visualization to that page. When opening a document through the API, however, it is empty. To achieve the same result as opening the document through the user interface, a call to the AutoConfigure method must be made.

## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.ApplicationDocumentNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(64, 0)] [ToolContextAttribute] public sealed class Document : DocumentNode, IServiceProvider
```

The Document type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ActiveDataTableReference](P_Spotfire_Dxp_Application_Document_ActiveDataTableReference.md) | Gets the active DataTable. That is, the active DataTable of the active Visual, if there is any. May return null. |
|   | [ActiveFilteringSelectionReference](P_Spotfire_Dxp_Application_Document_ActiveFilteringSelectionReference.md) | Gets the active filter. That is, the active filtering of the active page if there is any. May return null. |
|   | [ActiveMarkingSelectionReference](P_Spotfire_Dxp_Application_Document_ActiveMarkingSelectionReference.md) | Gets the active marking. That is, the active marking of the active Visual, if there is any. May return null. |
|   | [ActivePageReference](P_Spotfire_Dxp_Application_Document_ActivePageReference.md) | Gets or sets the currently active Page. Note: This property can return null, but cannot be set to null. |
|   | [ActiveVisualReference](P_Spotfire_Dxp_Application_Document_ActiveVisualReference.md) | Gets the active Visual. That is, the active Visual of the active Page, if there is any. May return null. |
|   | [Bookmarks](P_Spotfire_Dxp_Application_Document_Bookmarks.md) | Gets the collection of Bookmarks. The collection can be used to create new bookmarks or to find and apply existing ones. |
|   | [Calculations](P_Spotfire_Dxp_Application_Document_Calculations.md) | Gets the collection of executions of calculations. |
|   | [ColoringTemplates](P_Spotfire_Dxp_Application_Document_ColoringTemplates.md) | Gets the coloring templates. |
|   | [Compatibility](P_Spotfire_Dxp_Application_Document_Compatibility.md) | Gets settings for compatibility with older versions. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CustomNodes](P_Spotfire_Dxp_Application_Document_CustomNodes.md) | Gets the collection of custom nodes associated with this document. |
|   | [Data](P_Spotfire_Dxp_Application_Document_Data.md) | Gets the Data Manager, which can be used to access the data contained in this document. |
|   | [FilteringSchemes](P_Spotfire_Dxp_Application_Document_FilteringSchemes.md) | Gets the collection of filter schemes in the document. The FilteringSchemeCollection can be used to access and/or manipulate filters and filtering schemes. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [MarkerShapeDefinitions](P_Spotfire_Dxp_Application_Document_MarkerShapeDefinitions.md) | Gets an object that can be used to embed custom shapes in the document. |
|   | [ModManager](P_Spotfire_Dxp_Application_Document_ModManager.md) | Gets the mod manager. |
|   | [Pages](P_Spotfire_Dxp_Application_Document_Pages.md) | Gets the pages of this document. |
|   | [Properties](P_Spotfire_Dxp_Application_Document_Properties.md) | Gets the document properties. |
|   | [ScriptManager](P_Spotfire_Dxp_Application_Document_ScriptManager.md) | Gets the script manger. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [UseLightTooltips](P_Spotfire_Dxp_Application_Document_UseLightTooltips.md) | Gets or sets a value controlling if tooltips are rendered using dark text on a light background (as in pre 4.0 versions), or light text on dark background. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ApplyUserPreferences](M_Spotfire_Dxp_Application_Document_ApplyUserPreferences.md) | Applies the current user's preferences to a newly created document. |
|   | [AutoConfigure](M_Spotfire_Dxp_Application_Document_AutoConfigure.md) | Configures a newly created document with reasonable default values such as an initial page with a visualization on it and a filter panel containing default filters for all columns and hierarchies. |
|   | [Export](M_Spotfire_Dxp_Application_Document_Export.md) | Obsolete.Exports the document to PDF using the settings and saves the result in the specified directory. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetReports](M_Spotfire_Dxp_Application_Document_GetReports.md) | Gets the prepared Reports saved in the document. |
|   | [GetStyle](M_Spotfire_Dxp_Application_Document_GetStyle.md) | Gets the style properties for an element in the user interface. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetReport](M_Spotfire_Dxp_Application_Document_TryGetReport.md) | Tries to get the Report specified by name. |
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
|   | [INodeContextGetAncestorT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetAncestor__1.md) | Implements GetAncestorT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextGetServiceT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetService__1.md) | Implements GetServiceT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextIsDescendantOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_IsDescendantOf.md) | Implements IsDescendantOf(DocumentNode).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsBeginAggregatedTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_BeginAggregatedTransaction.md) | Implements BeginAggregatedTransaction.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction.md) | Implements ExecuteInvisibleTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction2.md) | Implements ExecuteInvisibleTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction2.md) | Implements ExecuteStickyTransaction(Guid, Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction2.md) | Implements ExecuteTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)[AnalysisApplicationOpen(String)](M_Spotfire_Dxp_Application_AnalysisApplication_Open_3.md)[AnalysisApplicationOpen(DataSource)](M_Spotfire_Dxp_Application_AnalysisApplication_Open.md)