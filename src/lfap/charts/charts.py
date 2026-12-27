import abc
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

class _Chart(abc.ABC):
  """
    _Chart is abstract class for all charts.

    Args:
      - chart_name (str): Name of the chart.
      - size (tuple): Size of the chart.
      - title (str): Title of the chart.
      - xlabel (str): Label of the x-axis.
      - ylabel (str): Label of the y-axis.
      - lengend (bool): Whether to show the legend.
      - grid (bool): Whether to show the grid.
  """

  def __init__(self,
               chart_name,
               size,
               title,
               xlabel,
               ylabel,
               lengend,
               grid):
    self.chart_name = chart_name
    self.size = size
    self.title = title
    self.xlabel = xlabel
    self.ylabel = ylabel
    self.lengend = lengend
    self.grid = grid

    self._fig, self._ax = plt.subplots(figsize=self.size, layout='constrained')

  def get_ax(self):
    return self._ax

  @abc.abstractmethod
  def _setup_chart(self):
    raise NotImplementedError

class LineChart(_Chart):
  """
    LineChart is a class for line charts.

    Args:
      - x_data (list): Data for the x-axis.
      - y_datas (list): Data for the y-axis.
      - labels (list): Labels for the lines.
      - line_styles (list): Line styles for the lines.
      - markers (list): Markers for the lines.
      - chart_name (str): Name of the chart.
      - size (tuple): Size of the chart.
      - title (str): Title of the chart.
      - xlabel (str): Label of the x-axis.
      - ylabel (str): Label of the y-axis.
      - lengend (bool): Whether to show the legend.
      - grid (bool): Whether to show the grid.
  """

  def __init__(self, x_data, y_datas, labels, line_styles, markers, chart_name="line-chart", size=(10,5), title="Line Chart", xlabel="xlable", ylabel="ylabel", lengend=True, grid=True):
    super().__init__(chart_name, size, title, xlabel, ylabel, lengend, grid)

    self.x_data = x_data
    self.y_datas = y_datas

    self.labels = labels
    if len(y_datas) != len(labels):
      raise ValueError('The number of labels should equal the number of lines')

    self.line_styles = line_styles
    if len(y_datas) != len(line_styles):
      raise ValueError('The number of line styles should equal the number of lines')

    self.markers = markers

    self._setup_chart()

  def _setup_lines(self):
    for y_data, label, line_style, marker in zip(self.y_datas, self.labels, self.line_styles, self.markers):
      self._ax.plot(self.x_data, y_data, label=label, linestyle=line_style, marker=marker)

  def _setup_chart(self):
    self._setup_lines()
    self._ax.set_title(self.title)
    self._ax.set_xlabel(self.xlabel)
    self._ax.set_ylabel(self.ylabel)

    if self.lengend:
      self._ax.legend()

    if self.grid:
      self._ax.grid(alpha=0.3)

class BarChart(_Chart):
  """
    BarChart is a class for bar charts.

    Args:
      - datas (list): Data for the bars.
      - labels (list): Labels for the bars.
      - series_labels (list): Labels for the series.
      - fmt (str): Format string for the data.
      - ylim (tuple): Range of the y-axis.
      - total_width_bar (float): Total width of the bars.
      - chart_name (str): Name of the chart.
      - size (tuple): Size of the chart.
      - title (str): Title of the chart.
      - xlabel (str): Label of the x-axis.
      - ylabel (str): Label of the y-axis.
      - lengend (bool): Whether to show the legend.
      - grid (bool): Whether to show the grid.
  """

  def __init__(self, datas, labels, series_labels=None, fmt="%.2f", ylim=None, total_width_bar=0.35, chart_name="bar-chart", size=(10,5), title="Bar Chart", xlabel="xlable", ylabel="ylabel", lengend=True, grid=True):
    super().__init__(chart_name, size, title, xlabel, ylabel, lengend, grid)
    self.datas = np.array(datas)

    if self.datas.ndim not in (1, 2):
      raise ValueError('The number of datas should be 1 or 2') 
    if self.datas.shape[-1] != len(labels):
      raise ValueError('The number of labels should equal the number of datas')
    if self.datas.ndim == 2 and series_labels is not None and len(series_labels) != self.datas.shape[0]:
      raise ValueError('The number of series labels should equal the number of datas')
    if ylim is not None and (not isinstance(ylim, tuple) or len(ylim) != 2):
      raise ValueError('The ylim should be a tuple of length 2')
      
    self.labels = labels
    self.series_labels = series_labels
    self.fmt = fmt 
    self.ylim = ylim
    self.total_width_bar = total_width_bar

    self._setup_chart()
  
  def _setup_chart(self):
    x = np.arange(len(self.labels))
    rows = np.atleast_2d(self.datas)
    n = rows.shape[0]
    width = self.total_width_bar / n 

    for i in range(n):
      offset = (i - (n - 1) / 2) * width
      name = None

      if self.datas.ndim == 2:
        name = self.series_labels[i] if self.series_labels is not None else f"series {i+1}"
      
      bars = self._ax.bar(x + offset, rows[i], width, label=name)
      self._ax.bar_label(bars, fmt=self.fmt, fontsize=8, padding=2) 
    
    self._ax.set_xticks(x, self.labels)
    self._ax.set_title(self.title)
    self._ax.set_xlabel(self.xlabel)
    self._ax.set_ylabel(self.ylabel)

    if self.ylim is not None:
      self._ax.set_ylim(self.ylim)

    if self.grid:
      self._ax.grid(axis="y", alpha=0.3)
      self._ax.set_axisbelow(True)
    
    if self.lengend and self.datas.ndim == 2:
      self._ax.legend()

class ScatterChart(_Chart):
  """
    ScatterChart is a class for scatter charts.

    Args:
      - x_datas (list): Data for the x-axis.
      - y_datas (list): Data for the y-axis.
      - labels (list): Labels for the points.
      - cluster (bool): Whether to cluster the points.
      - s (int): Size of the points.
      - n_std (int): Number of standard deviations to show the cluster.
      - marker (str): Marker for the points.
      - chart_name (str): Name of the chart.
      - size (tuple): Size of the chart.
      - title (str): Title of the chart.
      - xlabel (str): Label of the x-axis.
      - ylabel (str): Label of the y-axis.
      - lengend (bool): Whether to show the legend.
      - grid (bool): Whether to show the grid.
  """

  def __init__(self, x_datas, y_datas, labels, cluster=False, s=30, n_std=2, marker="none", chart_name="scatter-chart", size=(10,5), title="Scatter Chart", xlabel="xlable", ylabel="ylabel", lengend=True, grid=True):
    super().__init__(chart_name, size, title, xlabel, ylabel, lengend, grid)
                              
    self.x_datas = np.array(x_datas)
    self.y_datas = np.array(y_datas)

    if self.x_datas.shape != self.y_datas.shape:
      raise ValueError('The shape of x_datas and y_datas should be the same')
    if self.x_datas.shape[0] != len(labels):
      raise ValueError('The number of labels should equal the number of datas')

    self.labels = labels
    self.cluster = cluster
    self.s = s
    self.n_std = n_std
    self.marker = marker

    self._setup_chart()
  
  def _draw_cluster(self, x, y, color="C0", n_std=2, alpha=0.15, show_center=True):
    pts = np.column_stack([x, y])
    if len(pts) < 3:                       
      return

    center = pts.mean(axis=0)
    vals, vecs = np.linalg.eigh(np.cov(pts.T))   
    vals = np.clip(vals, 0, None)                
    angle = np.degrees(np.arctan2(vecs[1, 1], vecs[0, 1]))
    width, height = 2 * n_std * np.sqrt(vals[::-1])

    self._ax.add_patch(Ellipse(center, width, height, angle=angle, facecolor=color, edgecolor=color, alpha=alpha))
    if show_center:
      self._ax.scatter(*center, color=color, marker=self.marker, s=150, edgecolors="black", zorder=3)
    self._ax.autoscale_view()
  
  def _setup_chart(self):
    for i, (x, y, label) in enumerate(zip(self.x_datas, self.y_datas, self.labels)):
      color = f"C{i}"
      self._ax.scatter(x, y, s=self.s, color=color, alpha=0.7, label=label)
      if self.cluster:
        self._draw_cluster(x, y, color=color, n_std=self.n_std)

    self._ax.set_title(self.title)
    self._ax.set_xlabel(self.xlabel)
    self._ax.set_ylabel(self.ylabel)
    
    if self.grid:
      self._ax.grid(alpha=0.3)
    
    if self.lengend:
      self._ax.legend()

class HistChart(_Chart):
  """
    HistChart is a class for histogram charts.

    Args:
      - datas (list): Data for the histogram.
      - labels (list): Labels for the histogram.
      - ylim (tuple): Range of the y-axis.
      - bins (int): Number of bins.
      - chart_name (str): Name of the chart.
      - size (tuple): Size of the chart.
      - title (str): Title of the chart.
      - xlabel (str): Label of the x-axis.
      - ylabel (str): Label of the y-axis.
      - lengend (bool): Whether to show the legend.
      - grid (bool): Whether to show the grid.
  """

  def __init__(self, datas, labels, ylim=None, bins=30, chart_name="hist-chart", size=(10,5), title="Hist Chart", xlabel="xlable", ylabel="ylabel", lengend=True, grid=True):
    super().__init__(chart_name, size, title, xlabel, ylabel, lengend, grid)

    self.datas = np.array(datas)

    if self.datas.shape[0] != len(labels):
      raise ValueError('The number of labels should equal the number of datas')
    
    self.labels = labels
    self.ylim = ylim
    self.bins = bins 

    self._setup_chart()

  def _setup_chart(self):
    for data, label in zip(self.datas, self.labels):
      self._ax.hist(data, label=label, bins=self.bins, alpha=0.5)
    
    self._ax.set_title(self.title)
    self._ax.set_xlabel(self.xlabel)
    self._ax.set_ylabel(self.ylabel)

    if self.ylim is not None:
      self._ax.set_ylim(self.ylim)

    if self.grid:
      self._ax.grid(axis="y", alpha=0.3)
      self._ax.set_axisbelow(True)
    
    if self.lengend:
      self._ax.legend()

class HeatmapChart(_Chart):
  """
    HeatmapChart is a class for heatmap charts.

    Args:
      - datas (list): Data for the heatmap.
      - row_labels (list): Labels for the rows.
      - col_labels (list): Labels for the columns.
      - cmap (str): Colormap for the heatmap.
      - chart_name (str): Name of the chart.
      - size (tuple): Size of the chart.
      - title (str): Title of the chart.
      - xlabel (str): Label of the x-axis.
      - ylabel (str): Label of the y-axis.
      - lengend (bool): Whether to show the legend.
      - grid (bool): Whether to show the grid.
  """

  def __init__(self, datas, row_labels=None, col_labels=None, cmap="Blues", chart_name="heatmap-chart", size=(10,5), title="Heatmap Chart", xlabel="xlable", ylabel="ylabel", lengend=True, grid=True):
    super().__init__(chart_name, size, title, xlabel, ylabel, lengend, grid)

    self.datas = np.array(datas)

    if self.datas.ndim != 2:
      raise ValueError('The number of datas should be 2')
    if row_labels is not None and self.datas.shape[0] != len(row_labels):
      raise ValueError('The number of labels should equal the number of datas')
    if col_labels is not None and self.datas.shape[1] != len(col_labels):
      raise ValueError('The number of labels should equal the number of datas')
    
    self.row_labels = row_labels
    self.col_labels = col_labels
    self.cmap = cmap 

    self._setup_chart()
  
  def _setup_chart(self):
    im = self._ax.imshow(self.datas, cmap=self.cmap)
    self._fig.colorbar(im, ax=self._ax)

    for y in range(self.datas.shape[0]):
      for x in range(self.datas.shape[1]):
        color = "white" if self.datas[y, x] > (self.datas.min() + (self.datas.max() - self.datas.min()) / 2) else "black"
        self._ax.text(x, y, f"{self.datas[y, x]:.2f}", ha="center", va="center", color=color)
    
    if self.col_labels is not None:
      self._ax.set_xticks(np.arange(self.datas.shape[1]), self.col_labels)
    if self.row_labels is not None:
      self._ax.set_yticks(np.arange(self.datas.shape[0]), self.row_labels)
    
    self._ax.set_xlabel(self.xlabel)
    self._ax.set_ylabel(self.ylabel)
    self._ax.set_title(self.title)

class MultiChart(object):
  """
    MultiChart is a class for multi charts.

    Args:
      - mosaic (list): Mosaic for the charts.
      - figsize (tuple): Size of the figure.
      - layout (str): Layout of the figure.
  """

  def __init__(self, mosaic, figsize=(10,8), layout="constrained"):
    self._fig, self._ax = plt.subplot_mosaic(mosaic, figsize=figsize, layout=layout)
  
  def get_ax(self, name):
    return self._ax[name]
