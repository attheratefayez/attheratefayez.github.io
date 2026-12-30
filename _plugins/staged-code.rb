# Shows one source file growing stage by stage through an article.
#
# Mark the stages with comments in a file under _code/ (any language):
#   // @stage 2      the lines below appear in stage 2 and stay
#   // @stage 1-2    the lines below appear in stage 1 and are gone after stage 2 (such a file no longer compiles as is)
# A marker applies until the next one, and lines before the first marker are stage 1.
#
# In the article, {% stage ring_buffer.cpp 2 %} shows the code as of stage 2, with older lines dimmed.
#
# Self-check: ruby _plugins/staged-code.rb

module Jekyll
  module StagedCode
    MARKER = /@stage\s+(\d+)(?:-(\d+))?/

    # Returns [line, is_new] pairs for the code as it stands at the given stage.
    def self.lines_at(source, stage)
      first, last = 1, nil
      source.lines(chomp: true).filter_map do |line|
        if (marker = line.match(MARKER))
          first, last = marker[1].to_i, marker[2]&.to_i
          next
        end
        [line, first == stage] if first <= stage && (last.nil? || stage <= last)
      end
    end
  end
end

if $PROGRAM_NAME == __FILE__
  source = "a\n// @stage 1-2\nb\n// @stage 3\nc\n# @stage 2\nd\n"
  check = ->(stage, expected) { raise "stage #{stage}" unless Jekyll::StagedCode.lines_at(source, stage) == expected }
  check.(1, [['a', true], ['b', true]])
  check.(2, [['a', false], ['b', false], ['d', true]])
  check.(3, [['a', false], ['c', true], ['d', false]])
  puts 'ok'
  exit
end

module Jekyll
  class StageTag < Liquid::Tag
    def initialize(tag_name, markup, tokens)
      super
      @file, @stage = markup.split
      raise ArgumentError, "usage: {% stage file number %}, got '#{markup.strip}'" unless @stage&.match?(/\A\d+\z/)
    end

    def render(context)
      site = context.registers[:site]
      path = site.in_source_dir('_code', @file)
      # Rebuild the article when its code changes under `jekyll serve --incremental`
      page = context.registers[:page]
      site.regenerator.add_dependency(site.in_source_dir(page['path']), path) if page&.key?('path')

      lines = StagedCode.lines_at(File.read(path, encoding: 'UTF-8'), @stage.to_i)
      raise ArgumentError, "_code/#{@file} adds nothing in stage #{@stage}" if lines.none?(&:last)

      code = lines.map(&:first).join("\n")
      lexer = Rouge::Lexer.guess(filename: @file, source: code)
      formatter = Rouge::Formatters::HTMLLinewise.new(Rouge::Formatters::HTML.new, tag_name: 'span')
      html = formatter.format(lexer.lex(code)).gsub(/<span class="line-(\d+)">/) do
        %(<span class="#{lines[$1.to_i - 1].last ? 'stage-new' : 'stage-old'}">)
      end
      %(<figure class="highlight staged"><pre><code class="language-#{lexer.tag}" data-lang="#{lexer.tag}">#{html}</code></pre></figure>)
    end
  end
end

Liquid::Template.register_tag('stage', Jekyll::StageTag)
