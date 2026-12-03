# FilterPanel Class

| FilterPanel Class | Spotfire 15.1 API Reference |
| --- | --- |
A Filter Panel represents the contents of the Spotfire control panel that 

            can contain the data[filters](T_Spotfire_Dxp_Application_Filters_Filter.md).
Each Filter Panel contains one or more filter groups in which the filters are placed. These groups and the filters in them are accessible through the TableGroups property.

## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.ApplicationPanel](T_Spotfire_Dxp_Application_Panel.md)Spotfire.Dxp.Application.FiltersFilterPanelNamespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(15, 0)] public sealed class FilterPanel : Panel
```

The FilterPanel type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DockingPlacement](P_Spotfire_Dxp_Application_Panel_DockingPlacement.md) | Gets or sets the docking placement of the panel.(Inherited from[Panel](T_Spotfire_Dxp_Application_Panel.md).) |
|   | [FilteringSchemeReference](P_Spotfire_Dxp_Application_Filters_FilterPanel_FilteringSchemeReference.md) | Gets or sets the FilteringScheme to use. |
|   | [FiltersMatchingSearchPattern](P_Spotfire_Dxp_Application_Filters_FilterPanel_FiltersMatchingSearchPattern.md) | Gets an enumerator over the filters in this panel that match the expression given by InteractiveSearchPattern. |
|   | [InteractiveSearchPattern](P_Spotfire_Dxp_Application_Filters_FilterPanel_InteractiveSearchPattern.md) | Gets or sets the search pattern. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [PanelState](P_Spotfire_Dxp_Application_Panel_PanelState.md) | Gets or sets the PanelState of the panel.(Inherited from[Panel](T_Spotfire_Dxp_Application_Panel.md).) |
|   | [Placement](P_Spotfire_Dxp_Application_Panel_Placement.md) | Obsolete.Gets the placement of the panel.(Inherited from[Panel](T_Spotfire_Dxp_Application_Panel.md).) |
|   | [TableGroups](P_Spotfire_Dxp_Application_Filters_FilterPanel_TableGroups.md) | Gets the top level filter groups associated with data tables. |
|   | [Title](P_Spotfire_Dxp_Application_Panel_Title.md) | Gets the title of the panel.(Inherited from[Panel](T_Spotfire_Dxp_Application_Panel.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Panel_TypeId.md) | Gets the type identifier for the panel.(Inherited from[Panel](T_Spotfire_Dxp_Application_Panel.md).) |
|   | [Visible](P_Spotfire_Dxp_Application_Panel_Visible.md) | Gets or sets whether the panel is visible.(Inherited from[Panel](T_Spotfire_Dxp_Application_Panel.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ApplyOrganizationFrom](M_Spotfire_Dxp_Application_Filters_FilterPanel_ApplyOrganizationFrom.md) | Applies the filter organization, that is, visibility, selected state, groups and sort order from another filter panel to this instance. |
|   | [AutoConfigure](M_Spotfire_Dxp_Application_Filters_FilterPanel_AutoConfigure.md) | Configures this filter panel with a default FilteringScheme. |
|   | [AutoConfigure(FilterPanel)](M_Spotfire_Dxp_Application_Filters_FilterPanel_AutoConfigure_1.md) | Configures this filter panel from the specified source filter panel. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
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
[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)